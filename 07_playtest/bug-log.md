# 试玩缺陷记录（Bug Log）

| 字段 | 内容 |
|---|---|
| 用途 | 记录人工试玩 / 实机启动中发现的缺陷、复现方式、修复与验证结果 |
| 维护 | 主 Agent；与 `00_docs/decision-log.md`、`05_builds/README.md` 交叉引用 |
| 最近更新 | 2026-12-20（D-074） |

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

## BUG-002｜内部走查：大字号历史屏掉回小字 + 历史条目固定高度留白 + 快捷栏密集 / 触屏英文 + 结局卡继续按钮偏小（D-074）

| 字段 | 内容 |
|---|---|
| 发现日期 | 2026-12-20（内部 UI/UX 与阅读体验走查；非试玩反馈、非送审意见） |
| 发现版本 | v1.20（HEAD `90df9f0`） |
| 严重级别 | 中（阅读体验与无障碍一致性；不影响启动 / 存档 / 分支可达性） |
| 状态 | ✅ 已修复并通过全量自动化回归（见下） |

### 现象

1. **历史屏不跟随阅读字号**：设置把正文调到 175%（42 px 宋体、行距 1.8）后，`history_text` 仍是 24 px 黑体、`history_name_text` 仍是 22 px；`gui.history_height = 140` 让每条短句占固定 140 px，短句之间出现大片空白（v1.20 截图 `32-history` 可见）。
2. **快捷栏偏密、字号靠单点覆盖**：10 个按钮单行排列，其中「我现在需要离开」「阅读与内容」「静音 / 取消静音」各自写 `text_size 18`，其余走 `quick_button_text`，无分组，10 个按钮在一行里视觉上连成一片。触屏 `variant "touch"` 仍为英文 `Back / Skip / Auto / Menu`，且没有 D-072 的「静音 / 取消静音」。
3. **结局卡点击目标偏小、E-0 三尾无差别**：`lw_ending_card` 的「继续」只套 `lw_button` 样式、没有最小宽度；E-0《对的那句》的 A/B/C 三条接住尾巴在 4-07 正文里已经不同，结局卡却始终同一句台词。
4. **内部测试覆盖缺口**：t60 仅校验 7 张结局卡数量与 2 个标题（`E-C1` / `E-0`），未全量校验 7 个标题与 E-0 三尾台词；没有针对 175% 历史屏 / 快捷栏布局的用例；4-08 的 7 结局变体只做过一次性 `/tmp` 脚本走查，未常驻工具。

### 修复

- `gui.rpy`：`gui.history_height = None`（含 small variant）、`gui.history_spacing = gui.scale(14)`；`screens.rpy` `history_window` 加 `bottom_padding gui.scale(4)`。
- `accessibility.rpy`：`lw_apply_accessibility()` 增加 `history_text.font / size / line_spacing` 与 `history_name_text.font / size`（100%：24 / 20 px；175%：42 / 35 px）。
- `screens.rpy`：桌面 `quick_menu()` 拆为「离开 / 阅读与内容」+ 1 px 细分隔线 + 「回退 / 历史 / 快进 / 自动 / 存档 / 快存 / 快读 / 静音」两组；移除 3 处单独 `text_size`，`quick_button_text` 统一 19 px、`quick_button` padding `(10,3,10,3)`、纸色底条 `#F4EFE3E6`；触屏 `quick_menu()` 改中文并补「静音 / 取消静音」与纸色底条。
- `systems/reading_flow.rpy`：新增 `LW_ENDING_E0_TAIL_LINES`（A/B/C），`lw_ending_card_data()` 对 E-0 按 `ending_tail` 换台词（标题不变、仍无评分词）；「继续」`xminimum 280 padding (36,14,36,14)`。
- `testcases.rpy`：t60 强化（7 标题全量 + E-0 三尾台词 + 禁用词）；新增 t63（100% / 175% 对话、快捷栏、历史屏断言与截图 `118`～`121`）；新增常驻工具 `04_engine/tools/test_finale_variants.mjs`（4-08 九变体 × 四 `note_self` × 2 路径 = 72 路径）。

### 验证

| 项 | 结果 |
|---|---|
| Ren'Py lint | EXIT=0；3,391 dialogue blocks / 3,590 words / 109,536 characters / 143 menus / 17 images / 43 screens；无错误 |
| 4-08 变体走查（常驻工具） | `4-08 ALL PASS (9 variants x 4 note_self x 2 paths = 72 paths)` |
| 全量自动化 | 首轮 63 / 64 通过；t62 因测试脚本用 `advance`（`dismiss` 键）推进时键盘焦点仍留在刚点过的快捷栏「取消静音」按钮上而超时，改为鼠标点对话区 `click pos (640, 300)` 后重跑 PASSED，合计 64 / 64；截图基线 125 张（新增 `118`～`121`，重建 `105` / `107` / `113` 等受快捷栏 / 结局卡改动影响的基线）；详见 `00_docs/decision-log.md` D-074 |
| 资产校验 | manifest v0.25；`python3 04_engine/tools/verify_assets.py` 通过（详见 D-074） |

### 经验

- “设置了字号”不等于“所有文字都跟随了字号”：历史屏、手记输入框这类次级界面要单独纳入 `lw_apply_accessibility()` 与字号走查（t63 补上历史屏 175% 这一格）。
- 快捷栏按钮若部分在 screen 里写死 `text_size`，后续调整样式会出现“看起来差不多但不一致”；统一走命名样式，screen 只负责分组与语义。
- 涉及结局的测试要同时校验数据层（`LW_ENDING_CARDS` / `LW_ENDING_E0_TAIL_LINES`）与画面层（结局卡标题 / 截图），只数长度会漏掉文案串位。
- Ren'Py 测试里点过按钮后键盘焦点会留在该按钮上，`advance` 发出的 `dismiss` 键可能触发按钮而不是推进对话；涉及快捷栏交互后的推进，用 `click pos (...)` 走鼠标阅读路径更贴近真实操作。

---

## 版本记录

| 版本 | 日期 | 变更 |
|---|---|---|
| v0.1 | 2026-12-19 | 建立缺陷记录；登记 BUG-001（gui7 启动崩溃）的发现、根因、修复与实机验证 |
| v0.2 | 2026-12-20 | 新增 BUG-002（D-074 内部走查：历史屏字号联动 / 自适应高度、快捷栏统一与触屏中文化、结局卡继续加宽与 E-0 三尾台词、测试覆盖补强）；BUG-001 保持已修复 |
