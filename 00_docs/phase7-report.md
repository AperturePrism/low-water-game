# Phase 7 验收报告：最小可玩循环原型（v1.0）

| 字段 | 内容 |
|---|---|
| 版本 | v1.1（Phase 7 原型 + Phase 7.1 加固） |
| 日期 | 2026-12-19 |
| 状态 | **原型完成，D-101 ~ D-104 已获用户追认**（2026-12-19 用户回复“按你计划执行”）；Phase 7.1 加固已完成（175% 用例、PB-08 自动化、调试面板中文化、求助资源核实） |
| 代码提交 | `d1509ad`（Phase 7 原型）+ `7fb2740`（Phase 7.1 加固），均在 `main`；本报告与 `05_builds/README.md` 为紧随其后的文档提交 |
| 引擎 | Ren'Py 8.6.2.26112614（`~/Applications/renpy-8.6.2-sdk/`），工程 `04_engine/renpy/low-water/` |
| 授权依据 | 用户原话：“我睡了 你自行决断 自己完整先做 我睡醒检验”；2026-12-19 用户回复“按你计划执行”→ 追认 D-101 ~ D-104 并批准 Phase 7.1 加固 |

> 说明：四个关键决策已按推荐方案代决并写入 `decision-log.md`（D-101 A 引擎 Ren'Py；D-102 A 摄影参考 + 有限色板背景、3D 转 2D 半身立绘；D-103 B 7 个结局；D-104 A 不命名临床诊断）。已于 2026-12-19 获用户追认（“按你计划执行”）；D-102 在本原型中仅以“纸面 UI + 字体”落地，未产出任何美术资产。

---

## 1. 运行方式（源码 / 构建产物）

工作目录：`/Users/coldbreeze/Team Integration/光圈棱镜/low-water-game`

| 目的 | 命令 |
|---|---|
| 直接运行原型（开发态） | `~/Applications/renpy-8.6.2-sdk/renpy.sh 04_engine/renpy/low-water` |
| 语法检查 | `~/Applications/renpy-8.6.2-sdk/renpy.sh 04_engine/renpy/low-water lint` |
| 单条自动化用例 | `~/Applications/renpy-8.6.2-sdk/renpy.sh 04_engine/renpy/low-water test <用例名>`（如 `lw_t02_honest`；跑完执行 `lw_t99_reset_defaults`） |
| 一条命令重建 ink 生成物 | `node 04_engine/tools/ink_build.mjs`（inkjs 编译 `sample-scene.ink`/`cw02-stub.ink` → `game/ink_generated/*.rpy`） |
| 资产 hash 校验 | `python3 04_engine/tools/verify_assets.py` |
| ink 侧 25 路径枚举 + 5 条代表路径终态校验 | `python3 04_engine/tools/routes.py` |
| 构建 PC 包（Windows + Linux） | `~/Applications/renpy-8.6.2-sdk/renpy.sh ~/Applications/renpy-8.6.2-sdk/launcher distribute "$PWD/04_engine/renpy/low-water" --package pc --destination "$PWD/05_builds/dist" --no-update` |
| 构建 macOS 包 | 同上，`--package mac` |

发行包运行方式见 `05_builds/README.md`（macOS：解压 `low-water-0.1.0-prototype-mac.zip` → 双击 `low-water.app`，未签名需右键“打开”；PC 包：Windows 运行 `low-water.exe`，Linux 运行 `low-water.sh`）。

**F9 调试面板**：仅在开发态（`config.developer` 为真）可见，显示 `inkv_maintenance` / `inkv_exposure_sister` / `inkv_accuracy_sister` 等隐藏变量；发行包中 `config.developer` 为假，不显示。玩家界面全程无任何数值。

---

## 2. PB-01 ~ PB-13 逐项验收结果

| 编号 | 验收项 | 结果 | 证据（用例 / 截图 / 断言） |
|---|---|---|---|
| PB-01 | 主流程可玩 | **通过** | `lw_t01_boot`、`lw_t02_honest` 全流程跑通无报错：主菜单（`01-main-menu`）→ 开场总警告（`02-cw-intro`）→ 提示卡（`04-prompt-103`）→ 1-03 三段选择（`05`–`07`）→ CW-02 提示卡（`08`）→ 原型结束页（`09-proto-end`） |
| PB-02 | 机制正确 | **通过** | `routes.py`：ink 侧 25 条叶子路径全部枚举，5 条代表路径终态与 Ren'Py 实测逐条一致（见 §3 表）；`lw_t02` / `lw_t03` / `lw_t10` / `lw_t11` / `lw_t12` 共 12 个 `assert` 通过 |
| PB-03 | 选项收缩 | **通过** | `lw_t03_perform`：q1 表演 +1（→3）、q2 撒谎 +1（→4）后，q3 仅剩 2 项（拒绝选项不出现），截图 `10-choice-q3-contracted`；`maintenance < 4` 时 q3 为 3 项（`05`–`07`、`routes.py` 中 R1/R3/R4/R5 的 `q3 可见选项数=3`）。说明：ink 现有逻辑为 `maintenance >= 4` 隐藏拒绝，故「=5 时仅剩嗯类」在本场景体现为 q3 只剩「好。」与「看情况吧」两项、选「好。」后到 5（R2） |
| PB-04 | 无可见数值 | **通过** | 33 张截图（主菜单 / 警告 / 设置 / 历史入口 / 选项 / 跳过 / 结束页 / 150% 与 175% 大字号 / 快读与回滚后画面 / 历史屏）逐张目检无三轴数字、进度条、图标；变量仅在 F9 调试面板（`dev_panel.rpy`）与自动化断言中出现 |
| PB-05 | 内容警告 | **通过** | 开场总警告可完整阅读（`02-cw-intro`），逐项清单 10 条可滚动（`03-cw-list`）；提示卡提供「继续 / 跳过这段（看一句摘要）/ 在设置中修改」（`04-prompt-103`）；跳过路径显示摘要卡后继续（`12-skipped-note-103`）；设置「跳过并显示摘要」直达摘要卡（`21-cw04-skip-summary`，`lw_t07`） |
| PB-06 | 跳过零差异 | **通过** | `lw_t02`（CW-02 跳过并看摘要）：终态 0/2/1、`flag_cwc02_played == False`、`inkv_cw02_demo_seen == 1`；`lw_t03`（CW-02 播放这段）：终态 5/0/0、`flag_cwc02_played == True`、`inkv_cw02_demo_seen == 1`。两条路径均到达 `lw_proto_end`，占位段本身不改任何轴变量（`cw02-stub.ink` 无 `~` 赋值），差异只有 `flag_cwc02_played` |
| PB-07 | 跳过无惩罚 | **通过** | `lw_t04_skip_and_leave`：1-03 在提示卡选「跳过这段」→ 摘要卡 → 继续后变量保持 2/0/0（与进入场景前一致，`scene_flow.rpy` 跳过时根本不调用 ink），无任何负面提示、音效或结局标记；CW-02 选「跳过且不看摘要」同样只有 `inkv_cw02_demo_seen == 1` |
| PB-08 | 基础体验 | **通过** | `lw_t14_pb08`（7 断言）：文本历史（`32-history`，可读可返回）；快存/快读往返（`run QuickSave()` → `renpy.can_load("quick-1")`；快读后回到快存处，`inkv_maintenance` 由 2 回到 1，`30-after-quickload`）；回滚（点「回退」1 次退回 q1 选择屏，`inkv_maintenance` 由 1 回到 2，`31-after-rollback`）；自动推进设置（慢 22 / 中 15 / 关 → `afm_enable/afm_time` 正确）；跳过已读默认关、开启后 `config.allow_skipping=True` 且 `skip_unseen=False`。真实 UI 的「快读」带确认框（测试中以 `QuickLoad(confirm=False)` 直达） |
| PB-09 | 可读性 | **通过** | `lw_t09_big_font`（150% + 宋体 + 行距 1.8，截图 `24`–`26`）与 `lw_t13_font175`（175% + 宋体 + 行距 1.8 + 立即显示，断言 `style.say_dialogue.size == 42`、`lw_choice_text.size == 42`；截图 `27-intro-175pct-serif`、`28-dialogue-175pct-serif` 4 行正文完整无裁切、`29-choice-175pct-serif` 最长选项自动换行 2 行且按钮自适应高度）。修复了 init 后改样式不生效问题（`style.rebuild()`，见 D-024） |
| PB-10 | 离开入口 | **部分通过** | `lw_leave` 屏（`14-leave`）：「你停下来了。」+「返回标题 / 退出游戏 / 继续刚才的地方」，`lw_t04` 用 `Show("lw_leave")` 验证显示与返回；快捷栏首位与游戏菜单导航首位均为「我现在需要离开」；Esc 打开游戏菜单即可见。资源页 `lw_resources`（`17-resources`）已填入 2026-12-19 核实的热线条目（12356、北京心理援助热线、希望24热线、12355、紧急 110/120，来源见 `06_reference/crisis-resources.md`）；**“静音”仍由设置页主音量条承担，离开屏无单独一键静音按钮** |
| PB-11 | 工程化 | **通过** | `node 04_engine/tools/ink_build.mjs` 一条命令重建生成物（含 `# GENERATED FROM … sha256=…` 头与 `sources.json`；`sample-scene.json` 重编译 hash 不变）；`verify_assets.py`：校验通过 14 项、失败 0、计划中（无 hash）76 行；`renpy lint` 通过（68 dialogue blocks / 3 menus / 36 screens，0 error）；`routes.py` 全过 |
| PB-12 | 可交付 | **部分通过** | 已构建 macOS 包 `low-water-0.1.0-prototype-mac.zip`（61,589,801 B，内含 `low-water.app`，CFBundleName「低水位」）与 PC 包 `low-water-0.1.0-prototype-pc.zip`（67,422,185 B，Windows exe + Linux sh），zip 完整性测试通过、未夹带 `testcases.rpy` 与截图；`05_builds/README.md` 已写明运行方式、commit、校验和、待确认项。**未做**：对解压后的 `.app` 单击实机启动（避免用户睡眠中在桌面弹窗）；app 未签名 / 未公证，`CFBundleIdentifier` 为模板默认 `com.domain.game` |
| PB-13 | Android 包可安装可运行（D-083 追加） | **待验证** | 首个 APK `05_builds/dist/com.apertureprism.lowwater-0.1-release.apk`（201,835,939 B `070ad4b7…`；包名 `com.apertureprism.lowwater`、versionName 0.1 / versionCode 1797809991、minSdk 23 / targetSdk 36、ABI arm64-v8a / armeabi-v7a / x86_64；`apksigner verify` v1 + v2 + v3 通过；包内 37 条语音 / 31 条音频草稿 / 13 张立绘逐字节一致、mipmap 自适应图标已生成）。**未做**：在 Android 真机 / 模拟器安装、启动、触屏快捷栏与存档实测（本机无设备 / 模拟器） |

---

## 3. PB-02 代表路径对账（inkjs `routes.py` ↔ Ren'Py 自动化用例）

| 编号 | 路径（q1 → q2 → q3） | 终态 maintenance / exposure_sister / accuracy_sister | Ren'Py 用例 | 结果 |
|---|---|---|---|---|
| R1 | 如实到底：在贴标签 → 中午的面 → 这周我想自己待着 | 0 / 2 / 1 | `lw_t02_honest` | 一致 ✓ |
| R2 | 全表演：没干嘛看电视呢 → 楼下的炒粉 → 好。 | 5 / 0 / 0（q3 仅 2 项） | `lw_t03_perform` | 一致 ✓ |
| R3 | 中途如实：没干嘛看电视呢 → 中午的面 → 这周我想自己待着 | 2 / 2 / 1 | `lw_t10_midtruth` | 一致 ✓ |
| R4 | q3 拒绝·低暴露：在贴标签 → 楼下的炒粉 → 这周我想自己待着 | 2 / 1 / 0（exposure 只到 1，accuracy 0） | `lw_t11_q3_decline_low_exposure` | 一致 ✓ |
| R5 | q3 答应：在贴标签 → 中午的面 → 好。 | 1 / 1 / 0 | `lw_t12_q3_accept` | 一致 ✓ |

ink 叶子路径总数 25（与 Phase 2 `test-play.mjs` 枚举一致）。

---

## 4. 自动化用例与截图清单

`04_engine/renpy/low-water/game/testcases.rpy` 共 15 个用例（`renpy.sh <proj> test <名>` 运行）：

| 用例 | 覆盖 | 断言数 | 截图 |
|---|---|---|---|
| `lw_t01_boot` | 启动 → 主菜单 → 开始 → 开场警告 | 1 | 01, 02 |
| `lw_t02_honest` | R1 如实到底；清单/提示卡/跳过摘要/结束页 | 4 | 03, 04, 04b, 05–09 |
| `lw_t03_perform` | R2 全表演；选项收缩；CW-02 播放路径 | 2 | 10, 11 |
| `lw_t04_skip_and_leave` | 1-03 跳过摘要；CW-02 跳过不看摘要；离开屏 | 5 | 12, 13, 14 |
| `lw_t05_settings` | 设置面板打开、150%/宋体即时生效并恢复、资源页 | 4 | 15–18 |
| `lw_t06_settings_bottom` | 设置面板滚动至底部（音量 / 内容与安全） | 0 | 19, 20 |
| `lw_t07_cw04_skip_summary` | CW-04 设置「跳过并显示摘要」不弹提示卡直达摘要 | 3 | 21 |
| `lw_t08_prompt_cards_off` | 场景前提示卡关闭时直达正文 | 2 | 22, 23 |
| `lw_t09_big_font` | 150% + 宋体 + 行距 1.8 可读性 | 1 | 24–26 |
| `lw_t10_midtruth` | R3 中途如实 | 2 | — |
| `lw_t11_q3_decline_low_exposure` | R4 q3 拒绝·低暴露 | 2 | — |
| `lw_t12_q3_accept` | R5 q3 答应 | 2 | — |
| `lw_t13_font175` | 175% + 宋体 + 行距 1.8 可读性（PB-09） | 1 | 27–29 |
| `lw_t14_pb08` | 历史 / 快存快读 / 回滚 / 自动推进 / 跳过已读（PB-08） | 7 | 30–32 |
| `lw_t99_reset_defaults` | 恢复全部 persistent 设置为默认（收尾必跑） | 0 | — |

最新一轮结果：15 个用例全部 PASSED；断言合计 36 条全过（t01 1、t02 4、t03 2、t04 5、t05 4、t07 3、t08 2、t09 1、t10 2、t11 2、t12 2、t13 1、t14 7）。截图 33 张在 `04_engine/renpy/low-water/tests/screenshots/`（已在 `.gitignore` 中排除，仅作本机验收证据）。

---

## 5. V-01 / V-07 验证结论

- **V-01（ink → Ren'Py 集成）**：采用方案① `ink2renpy.mjs` 受限子集转换器。ink 保持单一事实来源（`01_narrative/ink/`），inkjs 编译 JSON 后由 `ink_build.mjs` 生成 `game/ink_generated/sample_scene.rpy`（knot → `label ink_sample_scene_<knot>`，变量 → `inkv_*`，`# cw:NN` → `call cw_segment_begin` + 跳过/摘要分支）。`sample-scene.json` 重编译后 sha256 与 Phase 2 完全一致（`07c583b6…`）。5 条代表路径在 Ren'Py 中终态变量与 inkjs 完全一致。**结论：成立**。
- **V-07（中文字体与断行）**：思源黑体（SourceHanSansCN-Regular.otf，8.4 MB）为正文默认字体，思源宋体（NotoSerifSC-Regular.otf，11.6 MB）为标题/名牌/设置切档字体，两者均为 SIL OFL，许可证随字体存放于 `game/fonts/` 并登记于 `asset-manifest.md`（FONT-01/02、FONT-LIC-01/02）。150% + 宋体 + 1.8 行距实测正常；Ren'Py 内置中文断行。**结论：成立**（175% 档待手测）。

**实现期踩坑与处理**（已写 D-024/D-025）：
1. `init python` 里改 `style.*` 后必须 `style.rebuild()`，否则字号/字体不生效（t09 曾出现 150% 仍按默认字号渲染）。
2. 测试用例文件末尾不能写 `exit`（会抛 `QuitException` 终止测试进程）。
3. 测试截图同名会做像素比对，重跑前需清空 `tests/screenshots/`；测试会写回本机存档目录，收尾必须跑 `lw_t99_reset_defaults`。
4. 测试框架 `click "…"` 会等待“交互发生变化”：点「快存」这类不改变交互的按钮会 5 秒超时 → 改用 `run QuickSave()`；真实 UI 的「快读」会弹确认框，测试用 `run QuickLoad(confirm=False)` 直达。
5. 测试语句 `assert` 不能混写变量与 screen：`assert screen "x"` 与 `$ assert 变量 == 值` 必须分开写；历史屏用 `click "返回"` 关闭（`run Return()` 无效）。
6. `lw_t13_font175` 会把 `lw_text_speed` 置 0（立即显示），用例末尾已恢复；测试之间共享 persistent，重跑带截图用例前先跑 `lw_t99_reset_defaults`（否则设置屏选中态变化会造成截图像素差异）。

---

## 6. 资产、校验与构建产物

- `asset-manifest.md` v0.2 新增：NA-05 `cw02-stub.ink`、NA-06 `cw02-stub.json`、NA-07 `sample_scene.rpy`、NA-08 `cw02_stub.rpy`、NA-09 `ink_vars.rpy`、NA-10 `sources.json`，以及字体 FONT-01/02、FONT-LIC-01/02；`verify_assets.py`：校验通过 14 项、外部 0、计划中（无 hash）76 行、失败 0。
- 新工具（非资产）：`04_engine/tools/ink2renpy.mjs`、`ink_build.mjs`、`verify_assets.py`、`routes.py`、`routes_enumerate.mjs`。
- 构建产物（`05_builds/dist/`，按 `.gitignore` **不入库**）：

| 文件 | 大小（bytes） | SHA-256 | 内容 |
|---|---|---|---|
| `low-water-0.1.0-prototype-mac.zip` | 61,589,801 | `83906635f2b65464121ac7371617aaed5cdb6502c3fdb7e198e96a33241d5fe5` | `low-water.app`（CFBundleName 低水位，版本 0.1.0-prototype） |
| `low-water-0.1.0-prototype-pc.zip` | 67,422,185 | `5f5842d332c7ed4238d1fcd71763f8e772714432024a321dc4c08fbef2928421` | Windows（`low-water.exe`）+ Linux（`low-water.sh`） |

两个 zip 均通过 `zipfile.testzip()`，已排除 `game/testcases.rpy(c)` 与 `tests/` 目录；`options.rpy` 的 `build.classify` 规则同步排除 `*.psd`、`*.md`、`*.bak`、`server/`、`__pycache__` 等。构建对应提交：`7fb2740`（Phase 7.1 加固后重建；Phase 7 基线为 `d1509ad`）。

---

## 7. 遗留问题与待确认项

| 编号 | 事项 | 状态 / 建议 |
|---|---|---|
| U-01 | 追认 D-101 ~ D-104 代决（Ren'Py / 风格 A / 7 结局 / 不命名疾病） | **已完成**：2026-12-19 用户回复“按你计划执行”即追认 |
| U-02 | PB-08 基础体验：回滚、存读档往返、自动推进、跳过已读开关 | **已完成（自动化）**：`lw_t14_pb08` 7 断言通过（快存快读、回滚、历史、自动推进设置、跳过已读）；仍建议你实机手动点一遍确认体验顺手 |
| U-03 | PB-09 175% 档实测；PB-12 解压后 `.app` 双击实机启动 | 175% **已完成**（`lw_t13_font175`，截图 27–29）；解压后 `.app` 双击启动仍待你在本机确认 |
| U-04 | 资源页号码核实（V-05）、分级复核（V-06）、叙事顾问协议与审读（V-04） | V-05 **已解决**（`06_reference/crisis-resources.md`，每次发版前复核）；V-04、V-06 仍未闭环 |
| U-05 | 设置最小集之外的 SET 项：TTS、改键、文本历史字号/背景不透明度、对话背景板透明度、一键静音按钮、设置页内中文标签补齐 | 属 SET-01~19 后续迭代；PB-10 的“一键静音”可随该轮补上（当前用主音量条） |
| U-06 | 构建相关：macOS app 未签名/未公证、`CFBundleIdentifier` 为 `com.domain.game`；未构建 Android/iOS | 发试玩包前把 identifier 改为 `com.lowwater.game` 并做 ad-hoc 签名说明 |
| U-07 | 音频：`audio_layers.rpy` 已注册 bgm_l1/l2/l3、amb、sfx_daily 多通道与 `lw_set_maintenance_layer()` 接口占位，`LW_AUDIO_AVAILABLE = False`，本原型静音；无任何美术资产 | 待美术/音频资产按 `asset-manifest.md` 导入并校验 hash |
| U-08 | 开发态调试面板字段中文化 | **已完成**（D-032：中文标签 + 变量名，仅开发版可见） |

## 8. 伦理自查（本阶段）

- 是否把疾病当谜底？否：1-03 只写“维持日常与一次电话”的处境，无诊断、无谜题化。
- 是否把角色简化为病例？否：沈禾的“能说出口 / 说不出口”由三轴与选项收缩呈现，无病例标签。
- 是否用“善意”包装矫正？否：姐姐的“别想太多。睡一觉明天就好了”被原文标为“没有说错任何地方，但没有落在最想说的地方”，准确呈现“理解质量”落差而非批判角色。
- 是否给玩家“管理病人”的错觉？否：界面无数值、无条、无图标；跳过零惩罚；结局重力中心未在本原型涉及（仅 1-03 与 CW-02 占位段）。
- 新增文本仅 `cw02-stub.ink`（占位演示，非正式剧本，仅写念头存在、无方法无过程，已标“原型演示”）与 UI 提示文案（沿用 `content-warning-plan.md` 口径）；**均待叙事顾问审读**（V-04）。

| 版本 | 日期 | 变更 |
|---|---|---|
| v1.0 | 2026-12-19 | Phase 7 首轮验收报告（PB-01 ~ PB-12、V-01/V-07、构建产物、遗留项） |
| v1.1 | 2026-12-19 | Phase 7.1 加固：追认 D-101~D-104；V-05 求助资源核实写入；t13（175%，PB-09 通过）、t14（PB-08 通过）；调试面板中文化；重建 mac/pc 包；PB 通过 10 项、部分通过 2 项 |
