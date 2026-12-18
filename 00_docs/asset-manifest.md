# 《低水位》资产清单（Asset Manifest）

| 字段 | 内容 |
|---|---|
| 版本 | v0.2（Phase 7 原型实现后更新：补字体、CW-02 占位与生成物登记） |
| 日期 | 2026-12-19 |
| 状态 | **登记表**：已存在的叙事资产/原型已填 hash；计划中的美术/音频/UI 资产 **尚未产出**，路径为“计划路径”，hash 一律为 `—（未产出）`，**不编造任何 hash** |
| 校验算法 | SHA-256（`shasum -a 256 <file>`） |
| 校验脚本 | `04_engine/tools/verify_assets.py`（Phase 7 已写入）：解析本表「路径 + 大小 + SHA-256」逐条校验，不一致即报错退出（用法：`python3 04_engine/tools/verify_assets.py`） |
| 大资产策略 | 源文件（PSD、未压缩 WAV、视频）存本机外部目录 `~/LowWaterAssets/`，**不进 Git 主库**、不入 GitHub LFS 免费层；Git 只保留导入游戏用的压缩/优化版（PNG / OGG）；单文件 > 50 MB 不进 LFS |
| AI 标注规则 | 凡 AI 辅助/生成，在“来源”列写明工具与日期，“AI 辅助”列写“是（情绪板/草稿，需人工重绘）”或“是（草稿/占位）”；最终资产不得为 AI 直接生成图（见 `project-charter.md` 11.4） |
| 关联 | `00_docs/production-plan.md`、`02_art/visual-direction.md`、`03_audio/audio-plan.md`、`00_docs/ethics-guidelines.md` 4.8 |

---

## 1. 已存在的资产（叙事与原型）

| ID | 类型 | 路径 | 大小（bytes） | SHA-256 | 来源 / 作者 | 授权 |
|---|---|---|---|---|---|---|
| NA-01 | ink 叙事脚本（示例场景 1-03） | `01_narrative/ink/sample-scene.ink` | 7,582 | `3ef6496ef340e14538d69ee4038d2e427c115514782d5fdcaa620d943262afd0` | 本项目原创（Phase 2） | 项目自有 |
| NA-02 | ink 编译产物（JSON） | `01_narrative/ink/sample-scene.json` | 8,265 | `07c583b69f01b586d4a0796964141d7819b1340eb1a0383b3db12c9f76a26fd8` | inkjs Compiler 编译 NA-01（Node v22.23.2） | 派生自 NA-01 |
| NA-03 | Twine 沙盒原型（源） | `01_narrative/prototypes/low-water-sandbox.twee` | 6,422 | `fe0a33cb1259006cdfdc37c4bdbd9da4ede5d062244787543c5603e3fec4f40b` | 本项目原创（Phase 2，Harlowe 3） | 项目自有 |
| NA-04 | Twine 沙盒原型（HTML） | `01_narrative/prototypes/low-water-sandbox.html` | 323,010 | `af889ae30eb9e4f50e23ddd908e295ab25710b03793c7ff4dc3d40e171a8979d` | tweego 2.1.1 编译 NA-03 | 派生自 NA-03 |
| NA-05 | ink 叙事脚本（CW-02 跳过机制演示占位，**非正式剧本**） | `01_narrative/ink/prototype/cw02-stub.ink` | 1,060 | `b8fa818341e8010bec792f87a3a3434a8d1b7277bec59a390ec54466eb185026` | 本项目原创（Phase 7 原型） | 项目自有 |
| NA-06 | ink 编译产物（CW-02 占位 JSON） | `01_narrative/ink/prototype/cw02-stub.json` | 717 | `d20c4597ee8e43eac37420ff266724dcb6796b3eac658217e0e092cc65158b69` | inkjs Compiler 编译 NA-05（Node v22.23.2） | 派生自 NA-05 |
| NA-07 | 生成物：示例场景 Ren'Py 脚本（勿手改，改 ink 后重跑 ink_build） | `04_engine/renpy/low-water/game/ink_generated/sample_scene.rpy` | 7,919 | `0dae2911b0bc5c565a5640acce7faf01bce03884fae4464c3a6a7431d8d958f5` | `04_engine/tools/ink_build.mjs` 由 NA-01 生成 | 派生自 NA-01 |
| NA-08 | 生成物：CW-02 占位 Ren'Py 脚本（同上） | `04_engine/renpy/low-water/game/ink_generated/cw02_stub.rpy` | 1,116 | `6a5eb459e302ed94642636eeb0a66ff71cf14d0a49fa5f7f5c71732d9075c98e` | `04_engine/tools/ink_build.mjs` 由 NA-05 生成 | 派生自 NA-05 |
| NA-09 | 生成物：ink 变量默认值（ink_vars.rpy） | `04_engine/renpy/low-water/game/ink_generated/ink_vars.rpy` | 238 | `c09b0089c4b193345a3ee26043248788ea3ad0ac0a580aa5662d27df3fd60e6d` | `04_engine/tools/ink_build.mjs` 生成 | 派生自 NA-01 / NA-05 |
| NA-10 | 生成物：ink 源文件校验清单（sources.json） | `04_engine/renpy/low-water/game/ink_generated/sources.json` | 1,642 | `314e0282eab95d181ecde9db116aaa6b921b80a0c3be8d5727a846cbeaae87d5` | `04_engine/tools/ink_build.mjs` 生成 | — |
| FONT-01 | 正文黑体：思源黑体 CN Regular（Source Han Sans CN，SubsetOTF） | `04_engine/renpy/low-water/game/fonts/SourceHanSansCN-Regular.otf` | 8,429,224 | `e2bc8a2e7f37474b774fff8db758681ece40bb6947a90d571bce9dd60671a8e4` | Adobe `adobe-fonts/source-han-sans` release 分支（经 jsDelivr 获取，2026-12-19） | SIL OFL 1.1（原文见 FONT-LIC-01） |
| FONT-02 | 标题衬线 / 易读宋体：思源宋体 CN Regular（Noto Serif SC，SubsetOTF） | `04_engine/renpy/low-water/game/fonts/NotoSerifSC-Regular.otf` | 11,625,800 | `e8f396decc1f0963a016a989c3d8852e863d1350996f573860a80767c83a1cd3` | Google / Adobe `googlefonts/noto-cjk` Serif/SubsetOTF/SC（经 jsDelivr 获取，2026-12-19） | SIL OFL 1.1（说明见 FONT-LIC-02） |
| FONT-LIC-01 | 思源黑体授权文件（OFL 1.1 原文） | `04_engine/renpy/low-water/game/fonts/LICENSE-SourceHanSans.txt` | 4,463 | `fcac737e761ec63dbfbdce11030a1780161920d80315edba9c8beff1c2bac5a2` | Adobe | SIL OFL 1.1 |
| FONT-LIC-02 | 思源宋体授权说明（依据上游 OFL 1.1 整理） | `04_engine/renpy/low-water/game/fonts/LICENSE-NotoSerifSC.txt` | 755 | `f7a2a52fb8a7d4f01abe46b65e7dd9a3ac87b6e8c30759c7b1411f4b1e5567b6` | 本项目整理 | SIL OFL 1.1 |

> 说明：
> - `01_narrative/` 下的 Markdown 文档属于设计文档（非运行时资产），不在此表逐条登记；如需校验可由 Git 历史保证。
> - NA-02（sample-scene.json）在 Phase 7 由 ink_build 重新编译后字节完全一致（hash 不变），无需更新。
> - 原型运行期没有图片 / 音频资产：主菜单、纸面对话框、选项、提示卡、设置面板均为引擎内纯色 + 字体绘制；音频通道已注册但 `LW_AUDIO_AVAILABLE = False`（no-op），因此 2.1–2.6 的资产仍为「未产出」。
> - 原型验收截图（27 张，运行 `renpy.sh … test <用例>` 生成）存于 `04_engine/renpy/low-water/tests/screenshots/`，属测试证据，非运行时资产，不入本表。

---

## 2. 计划中但尚未产出的资产（状态：未产出）

### 2.1 美术：背景（BG，计划路径 `02_art/final/bg/*.png`，1920×1080，源文件 `~/LowWaterAssets/src/psd/`）

| ID | 名称 | 计划路径 | 状态 | 来源 / 授权 / AI |
|---|---|---|---|---|
| BG-01a | 安澜堤·晨（水位标尺） | `02_art/final/bg/bg_01_dike_morning.png` | 未产出 | 自绘（摄影参考需授权）／待定／否 |
| BG-01b | 安澜堤·暮 | `02_art/final/bg/bg_01_dike_dusk.png` | 未产出 | 同上 |
| BG-01c | 安澜堤·夜 | `02_art/final/bg/bg_01_dike_night.png` | 未产出 | 同上 |
| BG-01d | 安澜堤·涨水（警戒线） | `02_art/final/bg/bg_01_dike_flood.png` | 未产出 | 同上 |
| BG-02 | 图书馆借阅室 | `02_art/final/bg/bg_02_library_reading.png` | 未产出 | 同上 |
| BG-03 | 图书馆旧书整理室 | `02_art/final/bg/bg_03_library_sorting.png` | 未产出 | 同上 |
| BG-04 | 洪闸巷 5 号楼单间（夜） | `02_art/final/bg/bg_04_room_night.png` | 未产出 | 同上 |
| BG-05a | 洪闸巷巷子·日 | `02_art/final/bg/bg_05_alley_day.png` | 未产出 | 同上 |
| BG-05b | 洪闸巷巷子·夜 | `02_art/final/bg/bg_05_alley_night.png` | 未产出 | 同上 |
| BG-06a | 7 号楼门口 | `02_art/final/bg/bg_06_door.png` | 未产出 | 同上 |
| BG-06b | 7 号楼出租屋内（夜） | `02_art/final/bg/bg_06_room_night.png` | 未产出 | 同上 |
| BG-07a | 堤下街·日 | `02_art/final/bg/bg_07_street_day.png` | 未产出 | 同上 |
| BG-07b | 堤下街·雨 | `02_art/final/bg/bg_07_street_rain.png` | 未产出 | 同上 |
| BG-07c | 堤下街·夜 | `02_art/final/bg/bg_07_street_night.png` | 未产出 | 同上 |
| BG-08a | 秀兰裁缝铺·内（开门） | `02_art/final/bg/bg_08_tailor_open.png` | 未产出 | 同上 |
| BG-08b | 秀兰裁缝铺·关门（木牌） | `02_art/final/bg/bg_08_tailor_closed.png` | 未产出 | 同上 |
| BG-09 | 姐姐家客厅 / 餐厅 | `02_art/final/bg/bg_09_sister_home.png` | 未产出 | 同上 |
| BG-10 | 姐姐家门口 / 楼道 | `02_art/final/bg/bg_10_sister_door.png` | 未产出 | 同上 |
| BG-11 | 澜江滩涂（暮） | `02_art/final/bg/bg_11_mudflat.png` | 未产出 | 同上 |
| BG-12 | 2 路公交站（小雨） | `02_art/final/bg/bg_12_bus_stop.png` | 未产出 | 同上 |
| BG-13 | 巷口炒粉摊（夜） | `02_art/final/bg/bg_13_stall_night.png` | 未产出 | 同上 |
| BG-14 | 澜江面（远景） | `02_art/final/bg/bg_14_river_wide.png` | 未产出 | 同上 |
| BG-15 | 社区医院走廊（可选） | `02_art/final/bg/bg_15_clinic.png` | 未产出 | 同上 |

### 2.2 美术：立绘（CH，计划路径 `02_art/final/characters/*.png`，900×1350 透明底）

| ID | 角色 / 变体 | 计划路径 | 状态 | 来源 / 授权 / AI |
|---|---|---|---|---|
| CH-SH-01~05 | 沈禾（站/坐 × 4 表情） | `02_art/final/characters/ch_shenhe_*.png` | 未产出 | 自绘（3D 基础模型转 2D）／待定／否 |
| CH-SQ-01~04 | 沈青（站/抱臂/提菜 × 4 表情） | `02_art/final/characters/ch_shenqing_*.png` | 未产出 | 同上 |
| CH-XY-01~04 | 许野（坐/靠墙 × 4 表情） | `02_art/final/characters/ch_xuye_*.png` | 未产出 | 同上 |
| CH-LX-01~04 | 林秀兰（缝纫机/门口 × 4 表情） | `02_art/final/characters/ch_linxiulan_*.png` | 未产出 | 同上 |

### 2.3 美术：CG 与结局卡（计划路径 `02_art/final/cg/*.png`）

| ID | 名称 | 计划路径 | 状态 | 来源 / 授权 / AI |
|---|---|---|---|---|
| CG-01 | 《家宴》 | `02_art/final/cg/cg_01_family_dinner.png` | 未产出 | 自绘／待定／否 |
| CG-02 | 《提前的勾》 | `02_art/final/cg/cg_02_ticks.png` | 未产出 | 同上 |
| CG-03 | 《四天》 | `02_art/final/cg/cg_03_four_days.png` | 未产出 | 同上 |
| CG-04 | 《关着的门》 | `02_art/final/cg/cg_04_closed_door.png` | 未产出 | 同上 |
| CG-05 | 《泥线》 | `02_art/final/cg/cg_05_mudline.png` | 未产出 | 同上 |
| EC-A1/A2/B1/B2/C1/C2/0 | 结局卡 7 张（CG/背景裁切 + 排版） | `02_art/final/cg/ending_*.png` | 未产出 | 派生自 CG/BG／—／否 |

### 2.4 UI（计划路径 `02_art/final/ui/*.png` + 引擎内样式）

| ID | 名称 | 状态 | 说明 |
|---|---|---|---|
| UI-01 ~ UI-12 | 主菜单、警告页、清单页、对话框与选项框、提示卡、暂停菜单、历史、设置、存读档、结局卡、资源页、章节选择 | 原型已以「引擎内纯色 + 字体」实现最小集合：主菜单、开场总警告 L1、完整清单 L3、纸面对话框、选项框、场景前提示卡 A/B、跳过摘要卡、阅读与内容设置、求助资源页、离开层、原型结束屏 | 需求见 `production-plan.md` 3.4；引擎内绘制不单独出图；「暂停菜单 / 历史 / 存读档 / 结局卡 / 章节选择」沿用 Ren'Py 内置界面（已中文化），结局卡待全量美术 |

### 2.5 音频（计划路径 `03_audio/final/*.ogg`，源文件 `~/LowWaterAssets/audio_src/*.wav`）

| ID | 名称 | 计划路径 | 状态 | 来源 / 授权 / AI |
|---|---|---|---|---|
| BGM-A/B/C × L1/L2/L3（9 条） | 堤上 / 关系 / 低水位夜 三层 | `03_audio/final/bgm_act{1,2,3}_{base,melody,event_01}.ogg` | 未产出 | 待定（自作曲或工具生成；若用 Mirli 等标注“AI 生成（草稿/占位）”） |
| AMB-01 ~ AMB-07（7 条） | 环境循环 | `03_audio/final/amb_*_loop.ogg` | 未产出 | 待定（自录/开源采样需记录授权） |
| SFX-01 ~ SFX-24（24 条） | 日常动作 / 界面 | `03_audio/final/sfx_*.ogg` | 未产出 | 待定 |
| 语音 | 无（首版不做） | — | 不适用 | — |

### 2.6 情绪板（`02_art/moodboard/`，非最终资产）

| ID | 说明 | 状态 | 规则 |
|---|---|---|---|
| MB-01 ~ | 情绪板 / 构图草图 / 色彩探索 | 未产出 | 若使用 AI 生成：文件名前缀 `ai-draft_`，本表登记“AI 辅助 / 不得作为最终资产”与生成工具、日期；不得用于真实人物肖像或受版权保护风格 |

### 2.7 字体与第三方资源（计划路径 `04_engine/<project>/fonts/`，Phase 7 确定）

> 字体已产出并登记在 **第 1 节**（FONT-01 思源黑体 = 正文默认；FONT-02 思源宋体 = 标题与设置项「字体：宋体（易读）」；FONT-LIC-01/02 为授权文件）。
> 「易读字体」无障碍设置项（SET-05）直接复用 FONT-02，不另存第三套字体。
> 待办 AM-03：把 FONT-LIC-01/02 复制/引用到 `08_legal/`（Phase 8 前完成）。

| ID | 名称 | 计划路径 | 状态 | 授权 |
|---|---|---|---|---|
| TOOL-01 | inkjs / tweego / Ren'Py / Node 等工具 | 本机 | 已安装（非项目资产） | 各自开源/免费授权，不随游戏分发（引擎运行时随构建分发，按引擎授权条款） |

---

## 3. 登记流程（产出任何资产时）

1. 在对应节新增/更新一行：ID、名称、导入路径、大小（字节）、SHA-256、来源（作者/工具/日期）、授权、“是否 AI 辅助”；
2. 大源文件登记外部路径（`~/LowWaterAssets/...`）与大小、hash；
3. 导入引擎前跑 `verify_assets`（Phase 7 实现）；不一致不得提交；
4. 资产替换/更新时保留旧 hash 到变更记录（不覆盖历史）。

## 4. 待办

| 编号 | 事项 | 时点 |
|---|---|---|
| AM-01 | ~~Phase 7 首次提交前：`verify_assets` 脚本 + `.gitattributes` / `.gitignore`~~ **已完成（2026-12-19）** | M0 |
| AM-02 | 背景/立绘“风格锚点”（2+2）登记 | M1 前 |
| AM-03 | 字体授权核实并复制授权文件到 `08_legal/` | M1 前 |
| AM-04 | 音频来源与授权逐条登记（含是否 AI 生成） | M4 前 |

| 版本 | 日期 | 变更 |
|---|---|---|
| v0.1 | 2026-12-19 | Phase 5 初始建立：登记 4 项已有资产（含 SHA-256），登记计划资产清单（未产出、不填 hash） |
| v0.2 | 2026-12-19 | Phase 7 原型实现后：新增 NA-05~NA-10（CW-02 占位 ink/JSON 与 ink_build 生成物）、FONT-01/02 与 FONT-LIC-01/02（含 SHA-256 与大小）；更新 UI 行（原型已引擎内实现最小集合）；AM-01 标记完成；NA-02 重编译字节一致（hash 未变）；2.1–2.6 计划资产仍为未产出 |