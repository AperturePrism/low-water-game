#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""export_script.py —— 把 ink 剧本导出为可读的 Markdown 全文（供人工审读 / 对话优化）。

只读取 01_narrative/ink/ 下的源文件（唯一事实来源），不改动任何脚本。
输出：01_narrative/exports/low-water-full-script-YYYY-MM-DD.md

用法：
    python3 04_engine/tools/export_script.py [--date YYYY-MM-DD]
"""
import argparse
import datetime
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
INK = os.path.join(ROOT, "01_narrative", "ink")
OUT_DIR = os.path.join(ROOT, "01_narrative", "exports")

ACT_ORDER = [
    ("prologue", "前引", "0-00 四样东西"),
    ("act1", "第一幕 低水位日常", ""),
    ("act2", "第二幕 关系产生代价", ""),
    ("act3", "第三幕 维持策略失效", ""),
    ("act4", "第四幕 学会在低水位里站立", ""),
]

SAMPLE = os.path.join(INK, "sample-scene.ink")

CJK = re.compile(r"[\u4e00-\u9fff]")


def han_count(s):
    return len(CJK.findall(s))


def parse_header(lines):
    meta = {}
    for ln in lines:
        if not ln.startswith("//"):
            break
        m = re.match(r"//\s*([a-zA-Z\-]+):\s*(.*)", ln)
        if m:
            meta[m.group(1)] = m.group(2).strip()
    return meta


def clean_inline(text):
    """把 {条件: A|B} 之类内联条件展开成可读形式。"""
    def repl(m):
        body = m.group(1)
        if ":" in body:
            cond, rest = body.split(":", 1)
            return "〔" + cond.strip() + "：" + rest.replace("|", " / ") + "〕"
        return "〔" + body + "〕"
    return re.sub(r"\{([^{}]*)\}", repl, text)


def parse_ink(path):
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    meta = parse_header(lines)
    blocks = []          # [(knot, [entries])]
    cur_knot = None
    cur = None
    depth = 0
    for raw in lines:
        line = raw.rstrip()
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("//") or stripped.startswith("INCLUDE") or stripped.startswith("VAR "):
            continue
        m = re.match(r"^=+\s*(.+?)\s*=+$", stripped)
        if m:
            cur_knot = m.group(1)
            cur = []
            blocks.append((cur_knot, cur))
            continue
        if cur is None:
            continue
        indent = len(line) - len(line.lstrip(" "))
        if stripped.startswith("#"):
            continue
        if stripped.startswith("///") and stripped.endswith("///"):
            cur.append(("beat", indent, stripped.strip("/ ").strip()))
            continue
        if stripped.startswith("->"):
            target = stripped[2:].strip()
            if target.upper() == "END":
                cur.append(("end", indent, ""))
            continue
        if stripped.startswith("~"):
            cur.append(("effect", indent, stripped[1:].strip()))
            continue
        if stripped.startswith("*") or stripped.startswith("+"):
            body = stripped[1:].strip()
            cond = ""
            mc = re.match(r"^\{([^{}]*)\}\s*(.*)$", body)
            if mc:
                cond = mc.group(1).strip()
                body = mc.group(2).strip()
            if body.startswith("["):
                end = body.find("]")
                text = body[1:end] if end != -1 else body[1:]
            else:
                text = body
            cur.append(("choice", indent, (clean_inline(text), cond)))
            continue
        if stripped in ("-", "- else:"):
            cur.append(("gather", indent, "否则" if "else" in stripped else ""))
            continue
        if stripped.startswith("{"):
            cur.append(("cond", indent, clean_inline(stripped)))
            continue
        if stripped == "}":
            cur.append(("endcond", indent, ""))
            continue
        cur.append(("text", indent, clean_inline(stripped)))
    return meta, blocks


def render_scene(path, title_prefix=""):
    meta, blocks = parse_ink(path)
    name = meta.get("scene", os.path.basename(path))
    out = []
    out.append("### " + (title_prefix + " " if title_prefix else "") + name)
    info = []
    for key, label in (("place", "地点"), ("cast", "人物"), ("time", "时间"), ("axes", "轴"), ("gates", "门槛"), ("cw", "CW")):
        if meta.get(key):
            info.append(label + "：" + meta[key])
    if info:
        out.append("")
        out.append("> " + " ｜ ".join(info))
    body = []
    for knot, entries in blocks:
        if not entries:
            continue
        body.append("")
        body.append("**▸ " + knot + "**")
        body.append("")
        for kind, indent, payload in entries:
            pad = "　" * max(0, (indent // 2) - 1)
            if kind == "beat":
                body.append("")
                body.append(pad + "**〔" + payload + "〕**")
            elif kind == "text":
                body.append(pad + payload)
            elif kind == "choice":
                text, cond = payload
                mark = "◇ " + text
                if cond:
                    mark += "　〔条件：" + cond + "〕"
                body.append(pad + mark)
            elif kind == "effect":
                body.append(pad + "　〔结算：" + payload + "〕")
            elif kind == "cond":
                body.append(pad + "〔" + payload.strip("{}") + "〕")
            elif kind == "gather":
                body.append(pad + ("〔汇合 / 否则〕" if payload else "〔汇合〕"))
            elif kind == "end":
                body.append("")
                body.append(pad + "**〔场景结束〕**")
    # 压缩多余空行
    text = "\n".join(out + body)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip(), meta


def outline_tables():
    """从 four-act-outline.md 摘出场景表（保留表格行，去掉表头分隔行）。"""
    p = os.path.join(ROOT, "01_narrative", "four-act-outline.md")
    with open(p, encoding="utf-8") as f:
        lines = f.read().split("\n")
    sections = []
    cur_title = None
    cur_rows = []
    for ln in lines:
        if ln.startswith("## "):
            if cur_title and cur_rows:
                sections.append((cur_title, cur_rows))
            cur_title = ln[3:].strip()
            cur_rows = []
        elif re.match(r"^\|\s*\d-\d\d\s*\|", ln) or re.match(r"^\|\s*0-\d\d\s*\|", ln):
            cur_rows.append(ln)
    if cur_title and cur_rows:
        sections.append((cur_title, cur_rows))
    return sections


def endings_table():
    p = os.path.join(ROOT, "01_narrative", "endings.md")
    with open(p, encoding="utf-8") as f:
        lines = f.read().split("\n")
    rows = []
    started = False
    for ln in lines:
        if ln.startswith("## 1. 结局总表"):
            started = True
            continue
        if started:
            if ln.startswith("## ") and "结局总表" not in ln:
                break
            if ln.startswith("|"):
                rows.append(ln)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    args = ap.parse_args()

    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = os.path.join(OUT_DIR, "low-water-full-script-%s.md" % args.date)

    scenes = []
    for folder, act_title, _ in ACT_ORDER:
        d = os.path.join(INK, folder)
        if not os.path.isdir(d):
            continue
        files = sorted(f for f in os.listdir(d) if f.endswith(".ink"))
        for f in files:
            scenes.append((folder, act_title, os.path.join(d, f)))
    if os.path.isfile(SAMPLE):
        scenes.append(("sample", "附录：示例场景", SAMPLE))

    total_han = 0
    total_lines = 0
    parts = []
    for folder, act_title, path in scenes:
        text, meta = render_scene(path)
        han = han_count(re.sub(r"^\*\*▸.*$", "", text, flags=re.M))
        total_han += han
        total_lines += text.count("\n") + 1
        parts.append((folder, act_title, text, han))

    doc = []
    doc.append("# 《低水位》完整故事线与台词全文")
    doc.append("")
    doc.append("> 版本：v1.48（D-111）｜导出日期：%s｜来源：`01_narrative/ink/`（唯一事实来源，脚本自动导出，勿手改本文件）" % args.date)
    doc.append(">")
    doc.append("> 体量：%d 个场景脚本，正文约 %s 汉字（全量导出计数，含所有分支与变体；正片主文口径为 103,434 汉字）。文中 `◇` 为选项，`〔结算〕` 为状态变化，`〔条件〕` 为分支或叙述变体，`▸` 为 ink 节点。" % (len(parts), format(total_han, ",")))
    doc.append("")
    doc.append("## 一、故事线总览")
    doc.append("")
    doc.append("**一句话**：一个与自己的精神状况长期共处的年轻人，在退水的小城里维持生活、维持三段关系，并被某个人准确地接住一次。")
    doc.append("")
    for title, rows in outline_tables():
        doc.append("### " + title)
        doc.append("")
        doc.append("| 编号 | 场景 | 地点 / 人物 | 内容 | 机制 | CW |")
        doc.append("|---|---|---|---|---|---|")
        for r in rows:
            cells = [c.strip() for c in r.strip().strip("|").split("|")]
            # 摘要列截短，完整内容在第二节
            if len(cells) >= 4:
                cells[3] = cells[3][:120] + ("…" if len(cells[3]) > 120 else "")
            doc.append("| " + " | ".join(cells) + " |")
        doc.append("")
    erows = endings_table()
    if erows:
        doc.append("### 结局总表")
        doc.append("")
        for r in erows:
            doc.append(r)
        doc.append("")
    doc.append("## 二、场景索引")
    doc.append("")
    doc.append("| # | 场景 | 汉字 | 选项 | CW |")
    doc.append("|---|---|---|---|---|")
    for i, (folder, act_title, text, han) in enumerate(parts, 1):
        title = text.split("\n", 1)[0].replace("### ", "").strip()
        choices = text.count("◇ ")
        cw = ""
        m = re.search(r"CW：([^｜\n]+)", text)
        if m:
            cw = m.group(1).strip()
        doc.append("| %d | %s | %s | %d | %s |" % (i, title, format(han, ","), choices, cw))
    doc.append("")
    doc.append("## 三、台词全文")
    doc.append("")
    cur_act = None
    for folder, act_title, text, han in parts:
        if act_title != cur_act:
            cur_act = act_title
            doc.append("## " + act_title)
            doc.append("")
        doc.append(text)
        doc.append("")
    doc.append("---")
    doc.append("")
    doc.append("## 四、审读用法建议")
    doc.append("")
    doc.append("- **先看场景标题下的 `轴`**：那里写明这场戏对维持成本 / 暴露节奏 / 理解质量做了什么；对白优化不应改变这些结算。")
    doc.append("- **每个 `◇` 都是一次「能说出口 / 说不出口」**：如果一个选项只是换语气、不换代价，它应当被合并或删掉；如果它换来了代价却没有让玩家感到，那是结算没被写进句子。")
    doc.append("- **注意 `〔条件〕` 段落**：这些是同一段对话的变体，最容易出现「解释机制」的说明腔，优先在这里找可删的句子。")
    doc.append("- **不要动**：`# cw` 标记段落、结局判定相关台词、被 `testcases.rpy` 断言保护的句子（改动需同步测试与 cue）。")
    doc.append("")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(doc) + "\n")

    print("导出：", out_path)
    print("场景数：%d｜正文汉字：%s｜行数：%s" % (len(parts), format(total_han, ","), format(total_lines, ",")))
    print("字节数：%s" % format(os.path.getsize(out_path), ","))


if __name__ == "__main__":
    sys.exit(main())