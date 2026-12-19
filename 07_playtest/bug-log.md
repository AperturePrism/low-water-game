# 试玩缺陷记录（Bug Log）

| 字段 | 内容 |
|---|---|
| 用途 | 记录人工试玩 / 实机启动中发现的缺陷、复现方式、修复与验证结果 |
| 维护 | 主 Agent；与 `00_docs/decision-log.md`、`05_builds/README.md` 交叉引用 |
| 最近更新 | 2026-12-19（D-050） |

---

## BUG-001｜macOS 发行包启动崩溃：`ModuleNotFoundError: No module named 'gui7'`

| 字段 | 内容 |
|---|---|
| 发现日期 | 2026-12-19（委托方“你直接打开我看看”后，解压 v1.8 mac 包实机启动） |
| 发现版本 | 发行包 v1.8（`05_builds/dist/low-water-0.1.0-prototype-mac.zip`，D-048 时构建，早于 `guisupport.rpy` 修复） |
| 严重级别 | Blocker（macOS 发行包双击无法进入主菜单） |
| 状态 | ✅ 已修复并实机验证（修复进入当前分支；3-05 接入后再次重建） |

### 现象与复现

1. 解压 `low-water-0.1.0-prototype-mac.zip`，执行 `xattr -dr com.apple.quarantine low-water.app` 后双击启动；
2. 启动立即退出，`low-water.app/Contents/Resources/autorun/traceback.txt` 报：
   `ModuleNotFoundError: No module named 'gui7'`，位置 `game/guisupport.rpy:15`（`init 100 python in gui` 无条件从 `config.renpy_base/launcher/game` 导入 SDK 专属的 `gui7`）；
3. 以 SDK 源码工程方式运行正常，故此前自动化测试与 lint 未暴露；发行包运行时不带 `launcher/game/gui7` 目录。

### 根因

`game/guisupport.rpy` 是 Ren'Py 工程模板自带脚本，`init 100 python in gui` 在任意运行时（含发行包）都尝试 `import` SDK launcher 目录下的 `gui7`；发行包中该路径不存在，导入抛错。发行包自身已带 `game/gui` 资源，不需要这一步。

### 修复

- 文件：`04_engine/renpy/low-water/game/guisupport.rpy`
- 改法：在 `init 100 python in gui` 中先 `from store import config`、`import sys, os`，检查 `_gui7_dir = os.path.join(config.renpy_base, "launcher", "game", "gui7")` 是否存在；仅当存在且不在 `sys.path` 时才插入并导入，否则跳过（发行包运行时不再依赖 `gui7`）。
- 回归：Ren'Py lint 通过；按 3-05 接入后的最终状态重建 mac / pc 包（见 `05_builds/README.md`）。

### 验证

| 项 | 结果 |
|---|---|
| 修复后首次构建实机启动（早于 3-05 接入的中间包） | 解压至 `/tmp/low-water-v18c/low-water.app`，`open` 启动进程存在（PID 63872），`autorun/traceback.txt` 不存在，界面进入主菜单；随后手动关闭测试实例 |
| 3-05 接入后重建包 | 见 `05_builds/README.md` v1.9 的最终 hash 与实机启动复核记录（D-050 / D-051） |
| 自动化 | 26 用例 / 59 断言 / 61 截图全部通过（`07_playtest` 与本日志不替代自动化） |

### 经验

- 发行包与 SDK 源码运行环境的差异必须在发行包上做一次真实启动冒烟；“lint 通过 + 源码工程能跑”不等于发行包能启动。
- 后续每次重建发行包，启动冒烟（解压 → 去隔离属性 → 启动 → 检查 `traceback.txt` 与进程）列为必做步骤（见 `05_builds/README.md` 验收清单）。

---

## 版本记录

| 版本 | 日期 | 变更 |
|---|---|---|
| v0.1 | 2026-12-19 | 建立缺陷记录；登记 BUG-001（gui7 启动崩溃）的发现、根因、修复与实机验证 |