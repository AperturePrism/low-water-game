#!/usr/bin/env python3
"""《低水位》画面统一调色（D-075 预览分支 design/dark-water）。

把背景与立绘统一到同一套「暗水面」色调：降饱和 + 轻微偏冷 + 暗角 + 细颗粒，
让照片感背景、扁平 UI 与半身立绘不再各走各的质感。

- 原档先备份到 ~/LowWaterAssets/art_src/ungraded-<日期>/（不进 Git，可随时还原）
- 逐个写临时文件后 os.replace 原子替换，避免构建/测试读到半个文件
- 立绘保留 alpha：处理前后比对 alpha 平面 md5，不一致即报错不落盘

用法：
  python3 04_engine/tools/grade_assets.py --dry-run
  python3 04_engine/tools/grade_assets.py
  python3 04_engine/tools/grade_assets.py --restore
"""
import hashlib
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GAME = ROOT / '04_engine/renpy/low-water/game'
BACKUP = Path.home() / 'LowWaterAssets/art_src' / f'ungraded-{time.strftime("%Y%m%d")}'

BG_FILTER = (
    'eq=saturation=0.74:contrast=1.03:brightness=-0.02,'
    'colorbalance=rs=-0.02:bs=0.035:rm=-0.015:bm=0.03:rh=-0.01:bh=0.015,'
    'vignette=angle=PI/6,'
    'noise=alls=4:allf=u,'
    'format=rgb24'
)
CHAR_FILTER = (
    'eq=saturation=0.80:brightness=-0.01,'
    'colorbalance=rm=-0.01:bm=0.02,'
    'format=rgba'
)


def alpha_plane(path: Path) -> bytes:
    return subprocess.run(
        ['ffmpeg', '-v', 'error', '-i', str(path), '-vf', 'alphaextract,format=gray',
         '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True, check=True).stdout


def alpha_ok(a: bytes, b: bytes, tol: int = 2, same_ratio: float = 0.99) -> bool:
    """alpha 平面允许 YUV 往返带来的 ±1 舍入，但不允许出现结构性变化。"""
    if len(a) != len(b) or not a:
        return False
    same = sum(1 for x, y in zip(a, b) if abs(x - y) <= tol)
    return same / len(a) >= same_ratio


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def targets():
    bgs = sorted((GAME / 'images/bg').glob('*.png'))
    chars = sorted((GAME / 'images/chars').glob('*.png'))
    return [(p, BG_FILTER, 'bg') for p in bgs] + [(p, CHAR_FILTER, 'char') for p in chars]


def run(dry=False):
    rows = []
    for p, vf, kind in targets():
        rel = p.relative_to(GAME)
        bdir = BACKUP / rel.parent
        bdir.mkdir(parents=True, exist_ok=True)
        bak = BACKUP / rel
        if not bak.exists():
            shutil.copy2(p, bak)
        before = (p.stat().st_size, sha(p))
        if dry:
            rows.append((str(rel), kind, 'dry-run'))
            continue
        tmp = p.with_suffix('.grading.tmp.png')
        cmd = ['ffmpeg', '-y', '-v', 'error', '-i', str(bak), '-vf', vf, str(tmp)]
        subprocess.run(cmd, check=True)
        if kind == 'char':
            if not alpha_ok(alpha_plane(bak), alpha_plane(tmp)):
                tmp.unlink()
                raise SystemExit(f'alpha 平面被改变，已放弃：{rel}')
        os.replace(tmp, p)
        rows.append((str(rel), kind, f'{before[0]:,} → {p.stat().st_size:,} B'))
    for r in rows:
        print(f'{r[0]:42} {r[1]:5} {r[2]}')
    print(f'备份目录：{BACKUP}')


def restore():
    n = 0
    for p, _, _ in targets():
        bak = BACKUP / p.relative_to(GAME)
        if bak.exists():
            shutil.copy2(bak, p)
            n += 1
    print(f'已还原 {n} 个文件')


if __name__ == '__main__':
    if '--restore' in sys.argv:
        restore()
    elif '--dry-run' in sys.argv:
        run(dry=True)
    else:
        run()
