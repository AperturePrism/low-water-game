#!/usr/bin/env python3
"""《低水位》资产校验：对照 00_docs/asset-manifest.md 的「路径 + 大小 + SHA-256」逐条校验。

用法：
    python3 04_engine/tools/verify_assets.py            # 在仓库任意位置运行
    python3 04_engine/tools/verify_assets.py --quiet

规则（与 asset-manifest.md 第 3 节登记流程一致）：
  * 表格行里同时出现 [纯反引号路径] 与 [反引号 64 位十六进制 SHA-256] 的行 → 校验对象；
      文件缺失 / 大小不符 / hash 不符 → 记一条 FAIL；
  * 反引号路径以 `~` 开头（外部大资产）→ 记为 EXTERNAL（本机不存在则提示，不计失败）；
  * 行内有反引号 hash 但路径单元格不是可解析路径 → FAIL（登记错误）；
  * 计划中、未产出的行（无 hash、路径含 `*` 或文件不存在）→ 记为 PLANNED（不校验、不报错）。

退出码：0 = 全部通过；1 = 有 FAIL。
"""
import hashlib
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MANIFEST = os.path.join(ROOT, "00_docs", "asset-manifest.md")

CELL_CODE = re.compile(r"^`([^`]+)`$")
HASH_RE = re.compile(r"^`([0-9a-f]{64})`$")
SIZE_RE = re.compile(r"^[\d,]+$")


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    quiet = "--quiet" in sys.argv
    if not os.path.exists(MANIFEST):
        print("FAIL: 找不到资产清单 %s" % MANIFEST)
        return 1

    verified = []
    external = []
    planned = 0
    fails = []

    with open(MANIFEST, encoding="utf-8") as f:
        lines = f.readlines()

    for lineno, line in enumerate(lines, 1):
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        hash_val = None
        size_decl = None
        path_val = None
        for c in cells:
            m = HASH_RE.match(c)
            if m:
                hash_val = m.group(1)
                continue
            m = CELL_CODE.match(c)
            if m and path_val is None:
                cand = m.group(1)
                if cand.startswith("~") or ("*" in cand) or (" " in cand):
                    continue
                if cand.endswith(".md") or cand.endswith(".py") or cand.startswith("http"):
                    continue
                path_val = cand
                continue
            if SIZE_RE.match(c):
                try:
                    size_decl = int(c.replace(",", ""))
                except ValueError:
                    pass

        if hash_val is None:
            # 没有 hash 的行：若路径存在，说明“已存在资产尚未登记 hash”
            if path_val and os.path.exists(os.path.join(ROOT, path_val)):
                fails.append("L%d: 已存在的文件未登记 SHA-256：%s" % (lineno, path_val))
            else:
                planned += 1
            continue

        if path_val is None:
            # 外部路径或格式不可解析
            raw = " ".join(c for c in cells if c.startswith("`"))
            if "~" in raw:
                external.append(raw)
            else:
                fails.append("L%d: 有 SHA-256 但找不到可校验的路径单元格" % lineno)
            continue

        if path_val.startswith("~"):
            external.append(path_val)
            continue

        full = os.path.join(ROOT, path_val)
        if not os.path.exists(full):
            fails.append("L%d: 已登记 hash 但文件缺失：%s" % (lineno, path_val))
            continue

        real_size = os.path.getsize(full)
        real_hash = sha256_of(full)
        if size_decl is not None and size_decl != real_size:
            fails.append("L%d: 大小不符 %s（清单 %d，实际 %d）" % (lineno, path_val, size_decl, real_size))
            continue
        if real_hash != hash_val:
            fails.append("L%d: SHA-256 不符 %s（清单 %s…，实际 %s…）" % (lineno, path_val, hash_val[:12], real_hash[:12]))
            continue
        verified.append((path_val, real_size))

    for path_val, size in verified:
        if not quiet:
            print("OK    %9d  %s" % (size, path_val))
    for path_val in external:
        if not quiet:
            print("EXTERNAL       %s" % path_val)

    print("—— verify_assets：校验通过 %d 项；外部/未校验 %d 项；计划中（无 hash）%d 行；失败 %d 项"
          % (len(verified), len(external), planned, len(fails)))
    for msg in fails:
        print("FAIL  " + msg)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())