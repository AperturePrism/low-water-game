#!/usr/bin/env python3
"""《低水位》原型 · ink 侧路径枚举与 5 条代表路径终态校验（PB-02）

作用：
  1. 调 node routes_enumerate.mjs 用 inkjs 枚举 sample-scene.json 的全部叶子路径（应为 25 条）；
  2. 按“选项文本前缀”定位 5 条代表路径，核对终态三元组 (maintenance / exposure_sister / accuracy_sister)；
  3. 打印与 Ren'Py 引擎侧对应的测试用例名，供 00_docs/phase7-report.md 引用。

用法：
  python3 04_engine/tools/routes.py            # 默认校验 01_narrative/ink/sample-scene.json
  python3 04_engine/tools/routes.py --json     # 输出机器可读结果

退出码：0 = 全部通过；1 = 有路径缺失或终态不一致；2 = 环境/调用错误。
"""
import json
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
STORY = os.path.join(ROOT, "01_narrative", "ink", "sample-scene.json")
ENUM = os.path.join(ROOT, "04_engine", "tools", "routes_enumerate.mjs")
EXPECTED_PATH_COUNT = 25

# 5 条代表路径：三段选择的文本前缀（依次为 q1 / q2 / q3）→ 期望终态三元组 → 对应 Ren'Py 测试用例
REPRESENTATIVE = [
    {
        "id": "R1", "name": "如实到底（如实 / 如实 / q3 拒绝）",
        "choices": ["「在贴标签", "「中午的面", "「姐，这周我想自己待着"],
        "expect": (0, 2, 1), "renpy_test": "lw_t02_honest",
        "note": "exposure 达 2 后拒绝，姐姐接住了（accuracy +1）",
    },
    {
        "id": "R2", "name": "全表演（表演 / 撒谎 / q3 答应）",
        "choices": ["「没干嘛，看电视呢", "「楼下的炒粉", "「好。」"],
        "expect": (5, 0, 0), "renpy_test": "lw_t03_perform",
        "note": "maintenance 到 4 时 q3 仅剩两项（拒绝被收缩）；选「好。」后到 5",
    },
    {
        "id": "R3", "name": "中途如实（表演 / 如实 / q3 拒绝）",
        "choices": ["「没干嘛，看电视呢", "「中午的面", "「姐，这周我想自己待着"],
        "expect": (2, 2, 1), "renpy_test": "lw_t10_midtruth",
        "note": "先表演后如实：maintenance 回落到 2，exposure 2，accuracy 1",
    },
    {
        "id": "R4", "name": "q3 拒绝·低暴露（如实 / 撒谎 / q3 拒绝）",
        "choices": ["「在贴标签", "「楼下的炒粉", "「姐，这周我想自己待着"],
        "expect": (2, 1, 0), "renpy_test": "lw_t11_q3_decline_low_exposure",
        "note": "maintenance < 4 时拒绝选项存在；但 exposure 只到 1，accuracy 仍为 0",
    },
    {
        "id": "R5", "name": "q3 答应（如实 / 如实 / q3 答应）",
        "choices": ["「在贴标签", "「中午的面", "「好。」"],
        "expect": (1, 1, 0), "renpy_test": "lw_t12_q3_accept",
        "note": "答应后 maintenance +1，无暴露增量、无 accuracy",
    },
]


def enumerate_paths():
    try:
        proc = subprocess.run(
            ["node", ENUM, STORY], capture_output=True, text=True, timeout=60
        )
    except FileNotFoundError:
        print("ERROR: 未找到 node，请确认 Node.js 已安装", file=sys.stderr)
        return None
    if proc.returncode != 0:
        print("ERROR: routes_enumerate.mjs 失败:\n" + proc.stderr, file=sys.stderr)
        return None
    return json.loads(proc.stdout)


def match_path(paths, prefixes):
    hits = []
    for p in paths:
        ch = p["path"]
        if len(ch) == len(prefixes) and all(c.startswith(pre) for c, pre in zip(ch, prefixes)):
            hits.append(p)
    return hits


def main():
    as_json = "--json" in sys.argv
    data = enumerate_paths()
    if data is None:
        return 2
    paths = data["paths"]
    ok = data["pathCount"] == EXPECTED_PATH_COUNT
    results = []
    for r in REPRESENTATIVE:
        hits = match_path(paths, r["choices"])
        if len(hits) != 1:
            results.append({**r, "expect": list(r["expect"]), "found": len(hits), "actual": None, "ok": False})
            ok = False
            continue
        v = hits[0]["vars"]
        tri = (v["maintenance"], v["exposure_sister"], v["accuracy_sister"])
        passed = tri == tuple(r["expect"])
        ok = ok and passed
        results.append({**r, "expect": list(r["expect"]), "actual": list(tri),
                        "choice_counts": hits[0]["choiceCounts"], "found": 1, "ok": passed})

    out = {"story": os.path.relpath(STORY, ROOT), "pathCount": data["pathCount"],
           "expectedPathCount": EXPECTED_PATH_COUNT, "ok": ok, "results": results}
    if as_json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print(f"ink 叶子路径：{data['pathCount']} 条（期望 {EXPECTED_PATH_COUNT}）")
        for r in results:
            tri = "/".join(map(str, r["expect"]))
            act = "/".join(map(str, r["actual"])) if r["actual"] else "—"
            mark = "PASS" if r["ok"] else "FAIL"
            cc = r.get("choice_counts")
            extra = f"  q3 可见选项数={cc[2]}" if cc else ""
            print(f"  [{mark}] {r['id']} {r['name']}  期望 {tri}  实际 {act}  → Ren'Py: {r['renpy_test']}{extra}")
        print("结果：" + ("全部通过" if ok else "存在失败"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())