# 《低水位》资产清单（Asset Manifest）

| 字段 | 内容 |
|---|---|
| 版本 | v0.25（**D-074 内部打磨：4-08《水位》补全 7 结局 + E-0 三尾收束回响（858 → 1,337 汉字；全库 94,840 汉字）；E-0 结局卡三尾台词；快捷栏统一 19 px / 双组分隔 / 触屏中文化并补静音；历史屏自适应高度 + 跟随阅读字号 / 字体 / 行距；结局卡「继续」加宽**；`reading_flow.rpy`、`screens.rpy`、`gui.rpy`、`accessibility.rpy`、`testcases.rpy` 与 4-08 的 ink / JSON / 生成 rpy / meta 更新；新增常驻走查工具 `test_finale_variants.mjs`（NA-198，4-08 72 路径）；t60 强化 + t63；全量 64 用例 / 资产校验 202 项 / 发行包 v1.21。未送审、未发布试玩、未回收反馈、未替换 AI 素材（D-073）；未新增美术 / 音频 / 视频资产。v0.24 及之前增补保留） |
| 版本（历史） | v0.24（**D-072 第四幕收束 + 七结局 + 片尾 + BGM-C 双分层 + PB-10 一键静音**：4-06《泥线》[S] 母题收束 / 4-07《后来的事》七结局结算 / 4-08《水位》片尾与求助资源指引（合计 9,231 汉字；全库 94,361 汉字）；`globals.ink` 增 `ending_id` / `ending_tail`（31 → 33 变量）；新增 BG-11 安澜堤秋日水尺 + 微动 WebM、BGM-C 程序化双分层（L1 夜风 pad / L2 稀疏拨音）、3 条结局语音；`reading_flow.rpy` 33 场景 + 结局卡 + 结束屏求助资源按钮；`scene_visuals.rpy` 4-06～4-08 映射；`audio_layers.rpy` BGM-C 双通道与环境/语音 cue；`screens.rpy` + `accessibility.rpy` PB-10 快捷栏一键静音；新增 NA-179～NA-197；全量 63 用例 / 新截图基线 / 资产校验 201 项 / 发行包 v1.20。v0.23 及之前增补保留） |
| 版本（历史） | v0.23（**D-070 UI/UX 纸面主题优化 + D-071 第四幕 4-05《接住 / 没有发生》落地 + AI 素材扩充包 v2**：主菜单 / 标准游戏菜单 / 确认框 / 选项 / 对话窗 / 快捷栏纸面化与中文化；4-05 E-0 触发点（A/B/C 三接住版 + A/B/C 三 X 版，`flag_e0_happened` / `e0_tail`，不改写任何轴）7,975 汉字 / 17 knots / 59 choices；新增 BG-10 公交站背景 + 微动 WebM、3 条核心台词语音、雨伞 SFX；`globals.ink` 增 `flag_a3_open` / `flag_b2_pact` / `flag_e0_happened` / `e0_tail`（27 → 31 变量）；新增 NA-166～NA-178；试读 30 场景（至 4-05）；全量 52 用例 / 新截图基线 / 资产校验 / 发行包 v1.19。v0.22 及之前增补保留） |
| 版本（历史） | v0.22（**D-069 第四幕 4-04《工作台》+ AI 素材扩充包**：C 线 C-3 主选择（①「我想接。一周来三天行吗？」需 `place >= 1` 或 `exposure_C >= 2`，达标 → `flag_c3_took = true`、`place + 1`（clamp 2）；②③ 无变化；门槛不达标原位收缩；非 C 线简略背景零变量；6 微选项 + 手记 3 组 + `note_self`）；新增 10 张 AI 静帧（8 背景 + 林秀兰 / 许野透明立绘）、6 段 5 s 静帧微动 WebM 循环、BGM-B（BGM-C 被版权相似性检查拦截未重试，夜戏改 amb_night_low 铺底）、4 条环境循环、2 条 SFX、7 条 AI 合成角色语音（独立开关 SET-22）；新增 NA-126～NA-165；`scene_visuals.rpy` / `audio_layers.rpy` / `accessibility.rpy` / `reading_flow.rpy` / `testcases.rpy` 更新；试读 29 场景（至 4-04）；全量 46 用例 / 92 张验收截图（编号至 91，含 04b / 53b）/ 资产校验 169 项（NA 165 + FONT 4）；发行包 v1.18。v0.21 及之前增补保留） |
| 版本（历史） | v0.21（**D-068 第四幕 4-03《一床被单》落地**：`main_line == "A"` 完整展开（3 主选项：①「（把门打开。）姐，进来坐会儿吧。不过今天别收我屋子。」→ `exposure_A+1`（clamp 3）、②「（把门打开。）……也还好。」→ 无变化、③「（手放在门把上，没有拧。）……我没事。被单你放门口吧。」→ `maintenance+1`（clamp 5）；6 微选项 + 手记 3 组 + `note_self` + `accuracy_A>=2` 变体；`maintenance>=4` 变体）；其他主线（B / C / 空）为简略背景场景（无主选项、零变量、3 微选项 + 手记 3 组）；沈青立绘 worried / warm 扩用至 4-03（D-068）；新增 NA-123～NA-125（4-03 ink / JSON / `a4_03.rpy`）；`sources.json`（NA-10）与 `scene_visuals.rpy`（NA-99）更新；CW-04 三档；试读 28 场景（至 4-03）；全量 42 用例 / 87 截图基线 / 资产校验 129 项；发行包 v1.17。v0.20 及之前增补保留） |
| 日期 | 2026-12-20 |
| 状态 | **登记表**：已存在的叙事资产/原型已填 hash；计划中的美术/音频/UI 资产 **尚未产出**，路径为“计划路径”，hash 一律为 `—（未产出）`，**不编造任何 hash** |
| 校验算法 | SHA-256（`shasum -a 256 <file>`） |
| 校验脚本 | `04_engine/tools/verify_assets.py`（Phase 7 已写入）：解析本表「路径 + 大小 + SHA-256」逐条校验，不一致即报错退出（用法：`python3 04_engine/tools/verify_assets.py`） |
| 大资产策略 | 源文件（PSD、未压缩 WAV、视频）存本机外部目录 `~/LowWaterAssets/`，**不进 Git 主库**、不入 GitHub LFS 免费层；Git 只保留导入游戏用的压缩/优化版（PNG / OGG）；单文件 > 50 MB 不进 LFS |
| AI 标注规则 | **D-060（2026-12-19 用户拍板）**：demo 与可预见首版全部使用 AI 素材与 AI 制作，不设人工画师 / 配音 / 混音，后续打磨逐步替换 AI 素材。所有运行期美术 / 音频 / 语音统一标注“AI 生成（工具 + 日期）· demo 临时资产 · 后续打磨逐步替换”，不得称终稿、不进 `02_art/final/`；旧“AI 辅助稿 · 非人工重绘终稿 · 待替换”标注按新口径升级。不涉及真实人物肖像、不克隆真实人物声音、不模仿受版权保护的特定风格；AI 生成不放宽禁忌音效与内容红线。 |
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
| NA-08 | 生成物：CW-02 占位 Ren'Py 脚本（同上） | `04_engine/renpy/low-water/game/ink_generated/cw02_stub.rpy` | 1,151 | `735b7b3804aa2f86142f291a2c7870c8af6ea4e0515fe291d57c3bfbc4b91e15` | `04_engine/tools/ink_build.mjs` 由 NA-05 生成 | 派生自 NA-05 |
| NA-09 | 生成物：ink 变量默认值（ink_vars.rpy） | `04_engine/renpy/low-water/game/ink_generated/ink_vars.rpy` | 1,085 | `2ddab0f872d8946230ea8d4987d9a3cf0f69c7d685f94e1ab680760b4fd27197` | `04_engine/tools/ink_build.mjs` 生成 | 派生自 NA-01 / NA-05 |
| NA-10 | 生成物：ink 源文件校验清单（sources.json） | `04_engine/renpy/low-water/game/ink_generated/sources.json` | 26,760 | `89cc2ba91206dff1a4577efbbbcd25f3cad2c9d0a884d915d0908904eb73f55f` | `04_engine/tools/ink_build.mjs` 生成 | — |
| FONT-01 | 正文黑体：思源黑体 CN Regular（Source Han Sans CN，SubsetOTF） | `04_engine/renpy/low-water/game/fonts/SourceHanSansCN-Regular.otf` | 8,429,224 | `e2bc8a2e7f37474b774fff8db758681ece40bb6947a90d571bce9dd60671a8e4` | Adobe `adobe-fonts/source-han-sans` release 分支（经 jsDelivr 获取，2026-12-19） | SIL OFL 1.1（原文见 FONT-LIC-01） |
| FONT-02 | 标题衬线 / 易读宋体：思源宋体 CN Regular（Noto Serif SC，SubsetOTF） | `04_engine/renpy/low-water/game/fonts/NotoSerifSC-Regular.otf` | 11,625,800 | `e8f396decc1f0963a016a989c3d8852e863d1350996f573860a80767c83a1cd3` | Google / Adobe `googlefonts/noto-cjk` Serif/SubsetOTF/SC（经 jsDelivr 获取，2026-12-19） | SIL OFL 1.1（说明见 FONT-LIC-02） |
| FONT-LIC-01 | 思源黑体授权文件（OFL 1.1 原文） | `04_engine/renpy/low-water/game/fonts/LICENSE-SourceHanSans.txt` | 4,463 | `fcac737e761ec63dbfbdce11030a1780161920d80315edba9c8beff1c2bac5a2` | Adobe | SIL OFL 1.1 |
| FONT-LIC-02 | 思源宋体授权说明（依据上游 OFL 1.1 整理） | `04_engine/renpy/low-water/game/fonts/LICENSE-NotoSerifSC.txt` | 755 | `f7a2a52fb8a7d4f01abe46b65e7dd9a3ac87b6e8c30759c7b1411f4b1e5567b6` | 本项目整理 | SIL OFL 1.1 |


### 1.1 Phase 7.2 正式脚本（第一幕 1-01～1-08、第二幕 2-01～2-09、第三幕 3-01～3-04）登记

| ID | 类型 | 路径 | 大小（bytes） | SHA-256 | 来源 / 作者 | 授权 |
|---|---|---|---|---|---|---|
| NA-11 | ink 叙事脚本（1-01 水位标尺） | `01_narrative/ink/act1/1-01-water-gauge.ink` | 7,048 | `e6718c716039abcc5634091a6de589df3b4fe94ab5d76a94d5773fe8ee170276` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-12 | ink 叙事脚本（1-02 索书号） | `01_narrative/ink/act1/1-02-call-number.ink` | 7,875 | `47982b93a150557d02b1b88212867a1be037037470a1186349a2e37b58d7e31f` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-13 | ink 叙事脚本（1-04 巷口） | `01_narrative/ink/act1/1-04-alley-mouth.ink` | 6,433 | `ea82ec347a14d81126cf0c60255b0e1a25e84f7211f60403a1f558be4d143716` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-14 | ink 叙事脚本（1-05 下周三） | `01_narrative/ink/act1/1-05-next-wednesday.ink` | 6,632 | `56ee5d3c158148878417a9f8cb8f5260a9cc0bea2b32d3a16295e22ab58f3ff0` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-15 | ink 叙事脚本（1-06 周日的饭（A-1）） | `01_narrative/ink/act1/1-06-sunday-dinner.ink` | 12,152 | `296b7d8f4a99dfeeef7eb0b0f48211bb02ef0fe433c2ee0e982667d4e72a5c9e` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-16 | ink 叙事脚本（1-07 退水的滩涂） | `01_narrative/ink/act1/1-07-exposed-mudflat.ink` | 5,850 | `6f52137645bcaa453182fb2d827d63fa7bb62cc64e9270e216d172bc79f0769e` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-17 | ink 叙事脚本（1-08 第一格） | `01_narrative/ink/act1/1-08-first-notch.ink` | 5,186 | `0f838da98a41ba806df55491b40b68a55eb44aad87b6494d4baf651e27087b41` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-18 | ink 叙事脚本（2-01 表） | `01_narrative/ink/act2/2-01-the-table.ink` | 7,097 | `ba413d6577be1b04055e14525a704798bb0b38926fa0fd616c3493253793d872` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-19 | ink 叙事脚本（2-02 改裤脚（C-1）） | `01_narrative/ink/act2/2-02-hem.ink` | 7,494 | `92833f3433a5e99648e28a93b6674a0616cd9569a86a05d8db1241946e971c77` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-20 | ink 叙事脚本（2-03 梅雨） | `01_narrative/ink/act2/2-03-plum-rain.ink` | 6,796 | `31c678ea9771ab55a71ca5c15738a2bca112a4b20ceea779741a576996aff2a9` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-21 | ink 叙事脚本（2-04 外号（B-1）） | `01_narrative/ink/act2/2-04-nickname.ink` | 8,350 | `ca52703239da05f16be07a19e412932e36a12b9287396cbb44c54ee242eb7e22` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-22 | ink 叙事脚本（2-05 家宴（A-2）） | `01_narrative/ink/act2/2-05-family-feast.ink` | 13,144 | `ce0153b94f693f4b7ad253b357d336d575a097834f1febc441b253aaf58ec02f` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-23 | ink 叙事脚本（2-06 灰线（C-2）） | `01_narrative/ink/act2/2-06-chalk-line.ink` | 8,376 | `94fc50323f7eb687e1fb1956cd425fd3d6cdd90fc300e94beee567f73a8702f0` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-24 | ink 编译产物（JSON，1-01 水位标尺） | `01_narrative/ink/act1/1-01-water-gauge.json` | 7,925 | `007ffb9a14d637a78b7743e922040104136847488b86a393fb623fee19e55633` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-25 | ink 编译产物（JSON，1-02 索书号） | `01_narrative/ink/act1/1-02-call-number.json` | 8,490 | `c0ba4c48a3ea5554d6921bf1fe712a30c80872f91ea27b884a5efbcbd1dfa801` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-26 | ink 编译产物（JSON，1-04 巷口） | `01_narrative/ink/act1/1-04-alley-mouth.json` | 7,529 | `7e56f02acf58fa2cffdf223af92abc32908451b1664eb724512d54d80dfe96d8` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-27 | ink 编译产物（JSON，1-05 下周三） | `01_narrative/ink/act1/1-05-next-wednesday.json` | 7,618 | `adababfcb3450de872b70b8e9cf270ecb1a4a52a274419862581ff171769b3fa` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-28 | ink 编译产物（JSON，1-06 周日的饭（A-1）） | `01_narrative/ink/act1/1-06-sunday-dinner.json` | 13,316 | `bc71864218fa7361b8cc8276831e9033f73abf2abf4b303c8f7e943784253874` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-29 | ink 编译产物（JSON，1-07 退水的滩涂） | `01_narrative/ink/act1/1-07-exposed-mudflat.json` | 6,516 | `cb88469192684170f921cac668afcc6184fdf473d06d06771e35b430bb2bf62e` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-30 | ink 编译产物（JSON，1-08 第一格） | `01_narrative/ink/act1/1-08-first-notch.json` | 5,364 | `2319b2c2d3ced6de1568cb80aae3953617fc28d54a2de5206b6bdd271565aca8` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-31 | ink 编译产物（JSON，2-01 表） | `01_narrative/ink/act2/2-01-the-table.json` | 8,043 | `446dd5b640c06426f3a32522a6d446a92593019e12b8865c38e31d1cb43ac69a` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-32 | ink 编译产物（JSON，2-02 改裤脚（C-1）） | `01_narrative/ink/act2/2-02-hem.json` | 8,655 | `a070fa555d61718ef3126a75ef80c20d67f7ef7c4abbe99c70fb9cdadb7142c8` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-33 | ink 编译产物（JSON，2-03 梅雨） | `01_narrative/ink/act2/2-03-plum-rain.json` | 7,403 | `240b8ee867973cbc07cf5d99d568bbae520179846c894bd6bf6b14048b2781f3` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-34 | ink 编译产物（JSON，2-04 外号（B-1）） | `01_narrative/ink/act2/2-04-nickname.json` | 9,521 | `6b3660da84e227a5c891769b13f0e3a858145f059490a419cd446ea131c953d4` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-35 | ink 编译产物（JSON，2-05 家宴（A-2）） | `01_narrative/ink/act2/2-05-family-feast.json` | 14,004 | `515d2b8952dd8267ef53274cc7965dd947e30082f6cf4d30c6d61bc3f8a98a60` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-36 | ink 编译产物（JSON，2-06 灰线（C-2）） | `01_narrative/ink/act2/2-06-chalk-line.json` | 8,098 | `cee08b27728eb27b8b011783497ddd34dde6a82f5d4c5401a0aefc3ec35dabc4` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-37 | 生成物：Ren'Py 脚本（1-01 水位标尺，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a1_01.rpy` | 7,068 | `c1f8218721ab4a703d0e2cb064598b97b671fe6579b9d2607a652d5a9bc3089d` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-38 | 生成物：Ren'Py 脚本（1-02 索书号，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a1_02.rpy` | 7,528 | `d742c00273ccd1e176d685977a4aa54e2df66ec60e7891f0da6ee78bc6d38b79` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-39 | 生成物：Ren'Py 脚本（1-04 巷口，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a1_04.rpy` | 6,390 | `d9d1b6774a91ebbde9367fad7a82d1e111a4cf84fe55ea59bd5c1875053c15e4` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-40 | 生成物：Ren'Py 脚本（1-05 下周三，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a1_05.rpy` | 6,571 | `45cac358fc5f7918775f8092f7386a417e025b00e31da33b9fca01db4335020c` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-41 | 生成物：Ren'Py 脚本（1-06 周日的饭（A-1），勿手改） | `04_engine/renpy/low-water/game/ink_generated/a1_06.rpy` | 11,837 | `badf507e245446983e5c760653ec3168f7969fa9185ea38ca8181cac5b074855` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-42 | 生成物：Ren'Py 脚本（1-07 退水的滩涂，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a1_07.rpy` | 5,464 | `b920425074a4fe2dd253b239b25d987ca209b2667d48c53b8baaea9fa1325c90` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-43 | 生成物：Ren'Py 脚本（1-08 第一格，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a1_08.rpy` | 4,437 | `f981ab9597f17f1d71598233247fb3bb5753d8502b198f20edb925bbaf6dd579` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-44 | 生成物：Ren'Py 脚本（2-01 表，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_01.rpy` | 6,370 | `95485d868a016e9bb3b7b71938d4562d1e97de63f4203edbef54c3baa30b72ca` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-45 | 生成物：Ren'Py 脚本（2-02 改裤脚（C-1），勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_02.rpy` | 7,146 | `07e47a5135e399a0c440695a89d2aec5fe8a7d915b57275c4dba6889f3450980` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-46 | 生成物：Ren'Py 脚本（2-03 梅雨，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_03.rpy` | 6,072 | `a096880d69e00dc77901464d8efeceaf7e892fcbdcbe9d843a72b0726311bbcb` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-47 | 生成物：Ren'Py 脚本（2-04 外号（B-1），勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_04.rpy` | 8,106 | `090ac0f9c4b9b4c1e32e75c9c13de5149c4226ffe7407dcbf7a53a3111b0bd08` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-48 | 生成物：Ren'Py 脚本（2-05 家宴（A-2），勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_05.rpy` | 11,916 | `fe82c48b4b620d0b045972f40d74cbdc6db3f44f8127b1931abbb53a0351c088` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-49 | 生成物：Ren'Py 脚本（2-06 灰线（C-2），勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_06.rpy` | 6,863 | `e93879dc5bdbd7437b335b500771587e0eb572ba06c7bc17b84b40b31f6ffa32` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-50 | ink 叙事脚本（2-07 两点十七分） | `01_narrative/ink/act2/2-07-two-seventeen.ink` | 11,537 | `6415402045e5bebe210cac74e71beb0446340b4fefb670fd2e8b697258366a08` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-51 | ink 叙事脚本（2-08 提前的勾／表上的空格（A-转折）） | `01_narrative/ink/act2/2-08-early-tick.ink` | 15,951 | `7d835b918b4c07ce92e53e203344192be1057a293d77bdbca7bd64bf5ebe9ba3` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-52 | ink 叙事脚本（2-09 蝉（W-1 · 第二幕幕末）） | `01_narrative/ink/act2/2-09-cicada.ink` | 10,558 | `96a287df3f98b9e48863fc01e02273103a91100b63627846c1fdd84d2c7fb03d` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-53 | ink 编译产物（JSON，2-07 两点十七分） | `01_narrative/ink/act2/2-07-two-seventeen.json` | 11,819 | `511c08469842fe981701959448a679c04926a5c2fa4bcba4bef5fa9724c05305` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-54 | ink 编译产物（JSON，2-08 提前的勾／表上的空格（A-转折）） | `01_narrative/ink/act2/2-08-early-tick.json` | 17,476 | `ed297a44552f95964ca48e1b6980abac296d20a1696458c317fbf68618c56663` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-55 | ink 编译产物（JSON，2-09 蝉（W-1 · 第二幕幕末）） | `01_narrative/ink/act2/2-09-cicada.json` | 11,690 | `cf8ea7dab9bbc0e01f384d059063b4b3309aff8dc56002dc21e390bb9b7ea496` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-56 | 生成物：Ren'Py 脚本（2-07 两点十七分，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_07.rpy` | 10,673 | `dfb9ea56dcd5f8b6300ec339992237805eb006ac188a18df8af86bcfb044d0b5` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-57 | 生成物：Ren'Py 脚本（2-08 提前的勾／表上的空格（A-转折），勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_08.rpy` | 13,971 | `4883c63fb90efedc52ede4909f29d8e51e4e997f06ff6690a4d700699b2698c1` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-58 | 生成物：Ren'Py 脚本（2-09 蝉（W-1 · 第二幕幕末），勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_09.rpy` | 9,905 | `616b4bbec0d37a635117c12716b6282bcd4fb62a0c4ea75ffc8a53daa3f0c664` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-59 | ink 叙事脚本（3-01 涨水） | `01_narrative/ink/act3/3-01-flood.ink` | 17,639 | `25663b44c0b328c7214bb1e390d7a479e96d4a2e6a9af6272b75189428b9a128` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-60 | ink 叙事脚本（3-02 占线（[G] 选项收缩极端演示）） | `01_narrative/ink/act3/3-02-busy.ink` | 18,290 | `714b751f4e4b7a0a898b0cef6c48cc99685ee5b8f4614431668ef4e6f8ddad0c` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-61 | ink 编译产物（JSON，3-01 涨水） | `01_narrative/ink/act3/3-01-flood.json` | 18,078 | `6f08b2ad6e13fcb16f912896db1d55c247a3d25e56095db0966c4fc1dce34ca1` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-62 | ink 编译产物（JSON，3-02 占线） | `01_narrative/ink/act3/3-02-busy.json` | 19,609 | `c77cc879317c596439610bf74e1c92163e64bfe283adbe89c77bff568eea8eb5` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-63 | 生成物：Ren'Py 脚本（3-01 涨水，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a3_01.rpy` | 16,349 | `71000e3ef8b542899ff54f3513587eaa6c0a4c19ff6bd1d29d07d281235c3426` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-64 | 生成物：Ren'Py 脚本（3-02 占线，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a3_02.rpy` | 17,296 | `d9c6af377cbba4680ef59e26f1925e97176a3429b54ceb07686364d6695741b2` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-65 | ink 叙事脚本（3-03 四天（B-转折）；D-042 写实修订 4,239 汉字） | `01_narrative/ink/act3/3-03-four-days.ink` | 22,069 | `6583270bd544fb7fc9bd462450010dadf3f7c64e469b6ef6496af918bf564fef` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-66 | ink 编译产物（JSON，3-03 四天） | `01_narrative/ink/act3/3-03-four-days.json` | 21,899 | `f01775a956d3d66be7a3bf7e39b3ed2561d43c11905021902d3565d839972e5e` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-67 | 生成物：Ren'Py 脚本（3-03 四天，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a3_03.rpy` | 19,186 | `6984d1739a390470449b34995a19b6ef10e9dcbb0e8180f57536c31848ae1cee` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-68 | ink 叙事脚本（3-04 关着的门（C-转折）；D-044 新增 3,394 汉字；D-048 手记 + 5 处微选项 → 3,979 汉字） | `01_narrative/ink/act3/3-04-closed-door.ink` | 21,563 | `fd64d160d9ea02f09fa81a23a850093adc0754e86abdad40f640fde83f4305ad` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-69 | ink 编译产物（JSON，3-04 关着的门） | `01_narrative/ink/act3/3-04-closed-door.json` | 22,485 | `01257797280178154e567d0f833edb068d12d03dbc544c2ede8689f9fd02aca0` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-70 | 生成物：Ren'Py 脚本（3-04 关着的门，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a3_04.rpy` | 18,461 | `d3ecd270512b7d556716cb8ff38ddd6af4ea508fc620e6b0992540e61f17f4f1` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-84 | 引擎系统脚本（D-045「此刻手记」：折角便签入口 / 1.6 秒自动翻开 / 完整便签与玩家自述，D-048） | `04_engine/renpy/low-water/game/systems/note_card.rpy` | 10,420 | `e2e44f07f64832087797c97f513019a67dfe923ebab335b9e3504952c8980d44` | 本项目原创（Phase 7.2，D-045 / D-048） | 项目自有 |
| NA-85 | ink 叙事脚本（3-05 巡堤（B-3）；D-051 新密度：硬编码收缩旁路 + 6 处微选项 + 此刻手记词条 + `note_self` 引用；3,673 汉字） | `01_narrative/ink/act3/3-05-patrol.ink` | 19,367 | `60b46ba3325b7d3cc5609fd53f37cb433e4b3fa4d598a97159fbdf047566c6df` | 本项目原创（Phase 7.2，D-051） | 项目自有 |
| NA-86 | ink 编译产物（JSON，3-05 巡堤） | `01_narrative/ink/act3/3-05-patrol.json` | 20,101 | `07b357bba6e302a990d527e471ed5ad60c6e0b7d267b996385fee52a7fe3a19f` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-87 | 生成物：Ren'Py 脚本（3-05 巡堤，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a3_05.rpy` | 16,452 | `d765d8ccdcb3036c6c95200562ea2b0c07c95d8ceee026dc08c34d68c4f8edc4` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-88 | ink 叙事脚本（3-06 水退了（[S] 呼吸口）；D-053 新密度：无主选项 / 无结算、6 处微选项零变量、手记 3 组 + `note_self` 四选一；D-054 连续性修正 note_1 →「明天中午去姐家」；3,085 汉字） | `01_narrative/ink/act3/3-06-receded.ink` | 14,568 | `45f917aa759765dd3eba2997bfec4ef1ad49de7d4739cbe265d72d6033eb5373` | 本项目原创（Phase 7.2，D-053 / D-054） | 项目自有 |
| NA-89 | ink 编译产物（JSON，3-06 水退了） | `01_narrative/ink/act3/3-06-receded.json` | 15,437 | `62fcdd40580f8acec585925d09559fc7c5c956a665fbd71b6481b7fe2cdd448a` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-90 | 生成物：Ren'Py 脚本（3-06 水退了，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a3_06.rpy` | 12,819 | `142b2e4c3136ba491178f6e764f7c67d0ea6166d1baada454dae585544a4e9b6` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-91 | ink 叙事脚本（3-07 空白的表（A-3 分水岭）；D-054：主选项 3（含高准确度变体 ②）+ 6 处微选项零变量 + 手记 3 组 + `note_self` 四选一；① accuracy 判定 2/1/0；③ accuracy −1 例外；3,687 汉字 / 14 knots / 192 路径 3 终态） | `01_narrative/ink/act3/3-07-blank-table.ink` | 20,596 | `54782a761c930567bcc77ea17d75c1e2df2fd0d73e0b6ad98fcaa344fc86f815` | 本项目原创（Phase 7.2，D-054） | 项目自有 |
| NA-92 | ink 编译产物（JSON，3-07 空白的表） | `01_narrative/ink/act3/3-07-blank-table.json` | 22,006 | `2f456ae2b3d92fe7064d21fe8032f78645ce3c1c67488477e68647852da0538b` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-93 | 生成物：Ren'Py 脚本（3-07 空白的表，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a3_07.rpy` | 17,660 | `ac55c6702ea7d3a2519547cce9b887d61099fa5858d535aad40c2804d03ba345` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |

> 说明：
> - `01_narrative/` 下的 Markdown 文档属于设计文档（非运行时资产），不在此表逐条登记；如需校验可由 Git 历史保证。
> - NA-02（sample-scene.json）在 Phase 7 由 ink_build 重新编译后字节完全一致（hash 不变），无需更新。
> - v0.4：第一幕 1-06 与第二幕 2-01/2-02/2-04/2-05 仅补入变量上限 clamp（不改变任何单场路径终态）；NA-09（ink_vars.rpy）/NA-10（sources.json）随 ink_build 重跑更新；新增 NA-50～NA-58（2-07～2-09 的 ink/JSON/生成 rpy）。
> - v0.5：新增 NA-59～NA-64（3-01 涨水、3-02 占线 的 ink/JSON/生成 rpy）；NA-09（ink_vars.rpy）/NA-10（sources.json）随 ink_build 重跑更新（变量个数仍为 18）；2-07～2-09 及第一幕各文件 hash 未变。
> - v0.6：新增 NA-65～NA-67（3-03 四天 的 ink / JSON / 生成 rpy）；NA-09/NA-10 随 ink_build 更新（NA-10 sources.json 为 15,837 字节）；试读流程接入第三幕 3-01～3-03（共 19 场景）；截图基线 48 张。
> - v0.7：D-042 真实展现写实修订（3-03 正文 3,120→4,239 汉字；结构/变量/门槛不变）——NA-65（3-03 ink）/NA-66（JSON）/NA-67（a3_03.rpy）/NA-10（sources.json）随重编译更新；其余文件 hash 未变；截图基线 48 张重生成；`verify_assets.py` 校验通过。
> - v0.8：D-043 写实回修第一批（第一幕 7 场 + 第二幕 9 场正文补写实，不改结构 / 变量 / 门槛 / 结算）——NA-11～NA-58（act1/act2 的 ink / JSON / 生成 rpy，共 48 行中按实际变化的行）与 NA-10（sources.json）随重编译更新；其余文件 hash 未变；截图基线 48 张重生成；`verify_assets.py` 校验通过。
> - v0.10：D-046 后续素材路线（`00_docs/asset-roadmap.md` v1.0）+ 跨媒介 AI 草稿 3 条——新增 NA-81（视频微动 mp4）/NA-82（BGM 草稿 m4a）/NA-83（雨天环境 WAV）；`.gitattributes` 增 `.m4a` / `.aac`；最终资产仍全部“未产出”。
> - v0.11：D-048 D-045 试点落地（3-04《关着的门》手记 + 5 处微选项，3,394→3,979 汉字）——NA-68（3-04 ink）/NA-69（3-04 JSON）/NA-70（a3_04.rpy）/NA-09（ink_vars.rpy，24 变量）/NA-10（sources.json）更新；`globals.ink` 增 `note_1..note_5` / `note_self` 导致全部 20 个场景 JSON 重编译（字节增加 213 B/个）；新增 NA-84（`systems/note_card.rpy`）；其余 ink / rpy 生成物 hash 未变；`verify_assets.py` 通过 88 项。
> - v0.12：D-051 第三幕 3-05《巡堤》落地（3,673 汉字、9 knots、128 路径 / 2 终态）——新增 NA-85（3-05 ink）/ NA-86（3-05 JSON）/ NA-87（a3_05.rpy）；NA-10（sources.json，17,405 B）随 ink_build 更新；NA-70（a3_04.rpy）随 3-04 源 sha 刷新（18,461 B）；`ink_vars.rpy` 字节不变（仍 24 变量）；试读接入 21 场景（至 3-05）；26 用例 / 59 断言 / 61 截图基线。
> - v0.13：D-053 第三幕 3-06《水退了》[S] 呼吸口落地（3,086 汉字、8 knots、64 路径 / 1 终态、零变量变化）——新增 NA-88（3-06 ink）/ NA-89（3-06 JSON）/ NA-90（a3_06.rpy）；NA-10（sources.json，18,124 B）随 ink_build 更新；`ink_vars.rpy` 字节不变（仍 24 变量）；试读接入 22 场景（至 3-06）；27 用例 / 60 断言 / 64 截图基线。
> - v0.14：D-054 第三幕 3-07《空白的表》（A-3）落地（3,687 汉字、14 knots、192 路径 / 3 终态）——新增 NA-91（3-07 ink）/ NA-92（3-07 JSON）/ NA-93（a3_07.rpy）；NA-10（sources.json，18,981 B）、NA-88～NA-90（3-06 `note_1` 修正后重编译）更新；D-055 新增 NA-94（`bgm_dike_a_draft.mp3`）/ NA-95（`amb_rain_draft.mp3`）运行期占位；`ink_vars.rpy` 字节不变（仍 24 变量）；试读接入 23 场景（至 3-07）；31 用例 / 61 断言 / 69 截图基线。
> - v0.9：D-044 写实回修第二批 + 3-04 落地（3-01 3,287→3,772、3-02 2,972→3,481 汉字，仅正文；新增 3-04《关着的门》3,394 汉字）——新增 NA-68（3-04 ink）/NA-69（3-04 JSON）/NA-70（a3_04.rpy）；NA-59（3-01 ink）/NA-60（3-02 ink）/NA-61（3-01 JSON）/NA-62（3-02 JSON）/NA-63（a3_01.rpy）/NA-64（a3_02.rpy）/NA-10（sources.json）随重编译更新；结构 / 变量 / 门槛 / 结算 / CW 未改 act1、act2；截图基线 52 张（新增 49～52）；合入美术子 Agent Phase A 情绪板草稿 NA-71～NA-80（10 张 PNG，AI 辅助 · 需人工重绘；原补编 NA-68～77 因编号顺延顺移为 71～80）；`verify_assets.py` 校验通过。
> - 原型运行期没有图片 / 音频资产：主菜单、纸面对话框、选项、提示卡、设置面板均为引擎内纯色 + 字体绘制；音频通道已注册但 `LW_AUDIO_AVAILABLE = False`（no-op），因此 2.1–2.6 的资产仍为「未产出」。
> - 原型验收截图（64 张，运行 `renpy.sh … test <用例>` 生成；含 D-038 试读流程 3 张、D-039 2-07～2-09 3 张、D-040 第三幕 5 张、D-041 3-03 4 张、D-044 3-04 4 张、D-048 3-04 手记 / 微选项 5 张、D-051 3-05 4 张、D-053 3-06 3 张）存于 `04_engine/renpy/low-water/tests/screenshots/`（D-044 后 52 张；04b / 10 / 15 三张以 100% 黑体默认档为基线），属测试证据，非运行时资产，不入本表。

### 1.2 Phase A 情绪板 AI 草稿（NA-71 ～ NA-80；非最终资产，D-044 美术子 Agent 产出）

> 来源：`02_art/moodboard/`（美术子 Agent `o_000bJBeIJxj`，Phase A，2026-12-19，环境 `client:1044603:2319289411973820`）。**全部为 AI 辅助 · 情绪板草稿 · 需人工重绘，不得作为最终游戏资产、不进入运行期**（`project-charter.md` 11.4）。子 Agent 的 `manifest-addendum.md` 原编号 NA-68～NA-77，因 NA-68～NA-70 已由 3-04《关着的门》（D-044）登记，合入时顺延为 **NA-71～NA-80**（同序）。另见 `02_art/moodboard/README.md`、`style-review.md`。

| ID | 类型 | 路径 | 大小（bytes） | SHA-256 | 来源 / 作者 | 授权 |
|---|---|---|---|---|---|---|
| NA-71 | 情绪板 AI 草稿（BG-08 秀兰裁缝铺内 · 关门变体） | `02_art/moodboard/ai-draft_bg08_closed.png` | 3,871,783 | `196ca7b8ba8a7e6e6f05040b78b4443bcb77c6d6add4c3af059fea26bb0b1db6` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-72 | 情绪板 AI 草稿（CG-04《关着的门》） | `02_art/moodboard/ai-draft_cg04_closed-door.png` | 3,854,067 | `4210f4c5aa449775e3983b6744e2c9092050258361fb93cb503d9d3db72102cf` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-73 | 情绪板 AI 草稿（BG-07 堤下街） | `02_art/moodboard/ai-draft_bg07_dike-street.png` | 4,011,143 | `70b5caa0ee6faf288d362c4d9bc42edda1885b299865db2454377456cb4834b6` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-74 | 情绪板 AI 草稿（BG-01 安澜堤 · 水位标尺 · 晨） | `02_art/moodboard/ai-draft_bg01_gauge-morning.png` | 3,693,065 | `12fa3624c3b95b827bc7a32f3e20d018042132bec658f4db71553eed9efc335c` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-75 | 情绪板 AI 草稿（BG-08 秀兰裁缝铺内 · 开门） | `02_art/moodboard/ai-draft_bg08_open.png` | 3,576,652 | `bc703d5d31d7cb274611524f0cb096662c7249f51b7918fc4f19b62325111b57` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-76 | 情绪板 AI 草稿（CG-03《四天》） | `02_art/moodboard/ai-draft_cg03_four-days.png` | 3,242,201 | `02f9739c614494f8640f139bd0cdb3bb06d0b60bb19c88f76f77e7e7540f1504` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-77 | 情绪板 AI 草稿（林秀兰立绘 brief · 半身） | `02_art/moodboard/ai-draft_sp_lin.png` | 3,480,100 | `257ed4394ef75480fab3a5af4fe577d2d79be0bc8ecf5067a2b7e82b43d17204` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-78 | 情绪板 AI 草稿（沈禾立绘 brief · 半身） | `02_art/moodboard/ai-draft_sp_shen-he.png` | 2,733,453 | `a5a9b7f528516abd7e11d7fc4c29fb9fa2664eb9117e526e9ab261d3b8b7d526` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-79 | 情绪板 AI 草稿（沈青立绘 brief · 半身） | `02_art/moodboard/ai-draft_sp_shen-qing.png` | 3,376,387 | `8a52c82da8e50b4c52714ef17e6ba4f94180909876af75df2fbf1cfb26a2df0d` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-80 | 情绪板 AI 草稿（许野立绘 brief · 半身） | `02_art/moodboard/ai-draft_sp_xu-ye.png` | 3,393,570 | `806c94a385904a4e44e18ad9d68962115d7ff39ddbce0a49b0bd520d2190dd44` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |

### 1.3 跨媒介 AI 草稿与运行期占位（NA-81 ～ NA-83、NA-94 ～ NA-99、NA-119；非最终资产，D-046 / D-055 / D-056 / D-066）

> 来源：`02_art/video-drafts/`、`03_audio/drafts/`、`04_engine/renpy/low-water/game/audio/drafts/`、`02_art/phase-b-deliverables/`（主 Agent 与画师子 Agent，2026-12-19，环境 `client:1044603:2319289411973820`）。**全部为 AI 生成稿/草稿，均非最终资产**（D-060 统一口径：“AI 生成（工具 + 日期）· demo 临时资产 · 后续打磨逐步替换”）。NA-81 视频草稿源 mp4 仅作源资产；**D-066** 起其去音轨转码的运行期副本 **NA-119（WebM/VP9，5.06 s 静音循环）接入 3-01《涨水》`levee_morning` 段落**（画面中的红白警戒线、涨水的石阶与水位标尺与正文吻合；`library_arrive` 起回到纸面）。按用户要求（D-055），NA-82 / NA-83 的派生版 **NA-94（bgm_dike_a_draft.mp3）与 NA-95（amb_rain_draft.mp3）已作为运行期占位接入 Ren'Py 试读/原型**；**D-057 用户确认“音频默认保留”**：SET-21 默认开启并保留，可随时关闭、全程无声可通关；**D-065 起 SET-21 标签为「音频草稿（AI 生成 · 临时资产）」**，设置页说明为“本试玩版美术与音频均为 AI 生成（demo 临时资产）；后续打磨逐步替换。”**D-063（R1）** 经 `04_engine/tools/audio_pipeline.py` 重写 NA-94 / NA-95：真峰值降至 ≤ −3 dBFS（−3.4 / −3.1）、BGM 0.6 s 交叉淡化无缝 59.4 s、雨天 0.35 s 交叉淡化单位 ×9 = 133.857 s 无缝平铺（采样级接缝检查 ratio 0.03 / 0.27）；MP3 播放器层接缝待人工试听复核；草稿仍为 BGM-A 单轨混音（无 L1/L2 分轨），均非最终音频。后续按 R2–R6 用新的 AI / 自动化产物逐步替换，详见 `00_docs/asset-roadmap.md`、`03_audio/audio-plan.md` 与 `03_audio/audio-replacement-research.md`。

> **D-056 运行期美术（临时首版，AI 辅助稿）→ D-066 全素材接入**：用户确认“项目短期内不会有人工画师，先采用这份”，画师子 Agent Phase B 产出的 BG-08a（秀兰裁缝铺·内·开门）与沈青立绘 warm / worried 经清洁版复制进 `game/images/`（NA-96～NA-98，与交付源文件逐字节一致），由 `systems/scene_visuals.rpy`（NA-99）接入。**D-066（2026-12-20，用户“能接入的剧情全接入、能接入的素材全接入”）扩用**：BG-08a 用于 1-05《下周三》整场、2-02、2-06、2-09 去裁缝铺分支（`w_c` → `tail` 回纸面）、4-01《木牌》进店后（`inside` 起；3-04 门关着，刻意不用“开门”背景）；沈青立绘用于 1-06《周日的饭》（`schedule_appears` warm → `a1_no` worried → `after_lunch` warm）、2-05《家宴》（入场 warm → `b_no_unheard` worried → `tail` warm）、2-08《提前的勾》（`saw_table` 起 worried）、2-09 去姐姐家分支（`w_a` warm → `tail` 收起）、3-07（原有 lunch warm → choice worried → tail/departure warm）；视频 NA-119 用于 3-01 `levee_morning`；雨天环境草稿（NA-95）扩用到 3-01 `rain_and_umbrella` 起播（D-066，下一场景入口停止）。其余默念 / 纸面 / 夜堤场景保持 `bg paper`。**性质仍是 AI 生成 · demo 临时资产 · 后续打磨逐步替换**（D-060）：设置页说明已更新（D-065）；交付包 `02_art/phase-b-deliverables/README.md` 附 D-056 覆记；`worried` 版脸部椭圆遮罩边缘轻微接缝在 1280×720 运行缩放下已不明显（已知缺陷，待后续替换）。

| ID | 类型 | 路径 | 大小（bytes） | SHA-256 | 来源 / 作者 | 授权 |
|---|---|---|---|---|---|---|
| NA-81 | 视频草稿（AI 辅助 · 图生视频微动；BG-01 水位标尺晨 5.06 s / 1280×720 / 24 fps / HEVC+AAC） | `02_art/video-drafts/ai-draft_bg01_gauge-morning-loop.mp4` | 705,096 | `c1ae588824ca79507b29b57fe47f1d22f2c9bc63645578d29fe81319df92dd1a` | `video_generation`（seedance_2.0_fast，2026-12-19；参考情绪板 NA-71） | AI 辅助草稿 · 不得作为最终资产 |
| NA-82 | 音频草稿（AI 辅助 · 音乐；BGM-A「堤上」L1+L2 方向草稿 60.0 s / m4a） | `03_audio/drafts/ai-draft_bgm_dike_base.m4a` | 1,457,965 | `28289ab742a9f0bbf8d79a8b2d241f80dbda284c2ffc999cfec672f76c512a31` | `text_to_music`（2026-12-19） | AI 辅助草稿 · 需人工重编曲 / 校听，不得作为最终资产 |
| NA-83 | 音频草稿（AI 辅助 · 环境声；AMB-06 雨天方向草稿 15.2 s / WAV 44.1 kHz 16-bit 立体声） | `03_audio/drafts/ai-draft_amb_rain.wav` | 2,685,528 | `88049d2ae4bdbdfe3489944af0fd464321e6226f07ea6bd9c99efab0a4edfe17` | `text_to_audio_plus`（2026-12-19） | AI 辅助草稿 · 时长不足，仅试听，不得作为最终资产 |
| NA-94 | 音频草稿 · 运行期派生版（AI 生成 · 音乐；NA-82 经 R1 处理：0.6 s 尾头交叉淡化无缝 59.400 s / −20.3 LUFS / 真峰值 −3.4 dBFS / 44.1 kHz 立体声；旧版 60.0 s / 1,006,634 B `11a0c9fa…`） | `04_engine/renpy/low-water/game/audio/drafts/bgm_dike_a_draft.mp3` | 1,127,817 | `00877c7b2215dd6533401ba6161e8365fa667afd94997f18d3ee2c89e8be9145` | AI 生成（`text_to_music`，2026-12-19；源 NA-82）+ `audio_pipeline.py` R1 处理（2026-12-20，D-063）· demo 临时资产 · 后续打磨逐步替换 | 运行期占位，可 SET-21 关闭；非最终资产 |
| NA-95 | 音频草稿 · 运行期派生版（AI 生成 · 环境声；NA-83 经 R1 处理：0.35 s 交叉淡化单位 14.873 s ×9 = 133.857 s 无缝平铺 / −22.3 LUFS / 真峰值 −3.1 dBFS / 44.1 kHz 立体声；旧版 15.223 s / 312,542 B `af292e67…`） | `04_engine/renpy/low-water/game/audio/drafts/amb_rain_draft.mp3` | 2,428,262 | `8a7cd58673467dc8ba799aafadbeb9cc652ba5d3a11363fcb7216d6cc1a1df7b` | AI 生成（`text_to_audio_plus`，2026-12-19；源 NA-83）+ `audio_pipeline.py` R1 处理（2026-12-20，D-063）· demo 临时资产 · 后续打磨逐步替换 | 运行期占位，可 SET-21 关闭；非最终资产 |
| NA-96 | 临时首版运行期背景（AI 辅助稿 · BG-08a 秀兰裁缝铺·内·开门，1920×1080 PNG，3,037,550 B；D-056 用户批准） | `04_engine/renpy/low-water/game/images/bg/bg_08_tailor_open.png` | 3,037,550 | `e69c4e5a1dbfb55976e540a0b9b1b71f8b96c95e61c50caf0952dbabc444e24e` | 画师子 Agent Phase B（AI 辅助，2026-12-19）· 复制自 NA-100 | AI 辅助稿 · 临时首版运行期美术（非终稿，待人工重绘替换） |
| NA-97 | 临时首版运行期立绘（AI 辅助稿 · 沈青 warm 温和笑，900×1350 透明底 PNG，1,434,856 B；D-056 用户批准） | `04_engine/renpy/low-water/game/images/chars/shenqing_warm.png` | 1,434,856 | `423b3399b206e98ddb26a8b739e08806597a411f2b0830a86c5953ae9d644b39` | 画师子 Agent Phase B（AI 辅助，2026-12-19）· 复制自 NA-102 | AI 辅助稿 · 临时首版运行期美术（非终稿，待人工重绘替换） |
| NA-98 | 临时首版运行期立绘（AI 辅助稿 · 沈青 worried 着急，900×1350 透明底 PNG，1,437,746 B；D-056 用户批准） | `04_engine/renpy/low-water/game/images/chars/shenqing_worried.png` | 1,437,746 | `be3fd894f06a402b4d061c03edb1ca94bd1c26ca467a59d9f160a1ae043f6170` | 画师子 Agent Phase B（AI 辅助，2026-12-19）· 复制自 NA-103 | AI 辅助稿 · 临时首版运行期美术（非终稿，待人工重绘替换） |
| NA-99 | 运行期场景画面系统（`scene_visuals.rpy`：`lw_apply_scene_visual` / `lw_visual_on_label` / `label_callbacks` 注册 / `Movie` 视频背景；D-056 初版，D-066 扩用 BG-08a、沈青立绘与视频 NA-119，D-068 沈青立绘扩用 4-03《一床被单》：c_yes worried → c_yes_talk warm、c_deflect worried、c_closed 不显示、n_door worried、tail / n_back / scene_end 隐藏） | `04_engine/renpy/low-water/game/systems/scene_visuals.rpy` | 16,286 | `5e60ed1a2a17f742e35cfa2a7a1ef5ddd9b1f84678ed02f12257bfd4d0a7cb69` | 主 Agent（D-056，2026-12-19；D-066 / D-068，2026-12-20） | 项目自有代码 |

### 1.4 Phase B 美术交付包（AI 辅助稿，且被用户确认作为临时首版运行期资产；NA-100 ～ NA-107；D-056）

> 来源：`02_art/phase-b-deliverables/`（画师子 Agent，2026-12-19；外部源文件与 PSD 在 `/Users/coldbreeze/LowWaterAssets/phase-b/`，不进 Git）。**全部为 AI 辅助稿，非人工重绘终稿**；用户 D-056 确认“项目短期内不会有人工画师，先采用这份”。清洁版 NA-100～NA-103 与运行期 NA-96～NA-98 逐字节一致（`verify_assets` 同时校验）；标注预览 NA-104～NA-107 带“AI 辅助稿（非人工重绘终稿）”压字，不进入运行期。`worried` 版的已知遮罩边缘接缝与 BG/PSD 的 PARTIAL 项见交付包 `self-check.md` / `open-questions.md`。画师子 Agent 原始 README 中“不得作为运行期资产”的旧口径已被用户 D-056 覆盖，已在该 README 末尾追加附记。

| ID | 类型 | 路径 | 大小（bytes） | SHA-256 | 来源 / 作者 | 授权 |
|---|---|---|---|---|---|---|
| NA-100 | 交付包 · 背景清洁版（AI 辅助稿 · BG-08a 1920×1080 PNG） | `02_art/phase-b-deliverables/bg/bg_08_tailor_open_ai-assisted_1920x1080.png` | 3,037,550 | `e69c4e5a1dbfb55976e540a0b9b1b71f8b96c95e61c50caf0952dbabc444e24e` | 画师子 Agent Phase B（AI 辅助，2026-12-19） | AI 辅助稿 · 临时首版运行期美术（非终稿，待人工重绘替换） |
| NA-101 | 交付包 · 立绘素体（AI 辅助稿 · 沈青 base 900×1350 透明底 PNG；仅作基线模板，不进游戏） | `02_art/phase-b-deliverables/characters/ch_shenqing_base_ai-assisted_900x1350.png` | 1,434,856 | `423b3399b206e98ddb26a8b739e08806597a411f2b0830a86c5953ae9d644b39` | 画师子 Agent Phase B（AI 辅助，2026-12-19） | AI 辅助稿 · 模板（非终稿） |
| NA-102 | 交付包 · 立绘清洁版（AI 辅助稿 · 沈青 warm 900×1350 透明底 PNG） | `02_art/phase-b-deliverables/characters/ch_shenqing_warm_ai-assisted_900x1350.png` | 1,434,856 | `423b3399b206e98ddb26a8b739e08806597a411f2b0830a86c5953ae9d644b39` | 画师子 Agent Phase B（AI 辅助，2026-12-19） | AI 辅助稿 · 临时首版运行期美术（非终稿，待人工重绘替换） |
| NA-103 | 交付包 · 立绘清洁版（AI 辅助稿 · 沈青 worried 900×1350 透明底 PNG） | `02_art/phase-b-deliverables/characters/ch_shenqing_worried_ai-assisted_900x1350.png` | 1,437,746 | `be3fd894f06a402b4d061c03edb1ca94bd1c26ca467a59d9f160a1ae043f6170` | 画师子 Agent Phase B（AI 辅助，2026-12-19） | AI 辅助稿 · 临时首版运行期美术（非终稿，待人工重绘替换） |
| NA-104 | 交付包 · 标注预览（BG-08a 压字“AI 辅助稿（非人工重绘终稿）”） | `02_art/phase-b-deliverables/labeled_preview/bg_08_tailor_open_ai-assisted_1920x1080_labeled.png` | 2,912,516 | `9f4690f59e4b4c86c417dddd5f4ee4239c4ff1143fc27cafccdd0e52e0ae3a84` | 画师子 Agent Phase B（AI 辅助，2026-12-19） | AI 辅助稿 · 标注预览（不进运行期） |
| NA-105 | 交付包 · 标注预览（沈青 base 压字） | `02_art/phase-b-deliverables/labeled_preview/ch_shenqing_base_ai-assisted_900x1350_labeled.png` | 1,344,293 | `4f8609d6d92853f2b35f37343c97f3ec130c76ed0559826cc9d4186dc79aa6db` | 画师子 Agent Phase B（AI 辅助，2026-12-19） | AI 辅助稿 · 标注预览（不进运行期） |
| NA-106 | 交付包 · 标注预览（沈青 warm 压字） | `02_art/phase-b-deliverables/labeled_preview/ch_shenqing_warm_ai-assisted_900x1350_labeled.png` | 1,344,293 | `4f8609d6d92853f2b35f37343c97f3ec130c76ed0559826cc9d4186dc79aa6db` | 画师子 Agent Phase B（AI 辅助，2026-12-19） | AI 辅助稿 · 标注预览（不进运行期） |
| NA-107 | 交付包 · 标注预览（沈青 worried 压字） | `02_art/phase-b-deliverables/labeled_preview/ch_shenqing_worried_ai-assisted_900x1350_labeled.png` | 1,344,567 | `aef7c194f52b9322272e692f26048fd21e1d149b5248b13cce28d12a0a9e22c9` | 画师子 Agent Phase B（AI 辅助，2026-12-19） | AI 辅助稿 · 标注预览（不进运行期） |

| NA-108 | ink 叙事脚本（3-08 坐在堤上的人；D-059：CW-02 · 默认跳过并显示摘要；`# cw:02 # cw-skip`；后到的人按 weight_A/B/C 当前最高者分 A 姐姐 / B 许野 / C 林秀兰 / 未成线老陈四变体；无选项、零变量改动；1,605 汉字 / 2 knots / 1 路径 1 终态） | `01_narrative/ink/act3/3-08-person-on-dike.ink` | 9,040 | `4465c1fbe8fe2a61db0d59e6c7866eebe69b59f77c2680cae26665bd775d02ab` | 主 Agent（D-059，2026-12-19；待叙事顾问审读） | 项目原创文本 |
| NA-109 | ink 编译产物（JSON，3-08 坐在堤上的人） | `01_narrative/ink/act3/3-08-person-on-dike.json` | 8,120 | `c3dce6da11bb49a96c060550c35ad56e35b2e08bda10624959cd652cc51322ce` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-110 | 生成物：Ren'Py 脚本（3-08 坐在堤上的人，勿手改；含 `# cw-skip` 原文段 / 摘要段） | `04_engine/renpy/low-water/game/ink_generated/a3_08.rpy` | 7,187 | `f6e1a14be2701df04762b6d63d87dd9f430af03127f3093fb8670bb5d1984d6f` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-111 | ink 叙事脚本（3-09 最低的一格；D-062：W-2《撑不住之后，你想到谁》4 主选项 + 6 处微选项 + 手记 + note_self；① 姐姐 weight_A+2 / ② 许野 weight_B+2 / ③ 林师傅 weight_C+2 / ④ 谁也没想到 均 +0；幕末按 argmax + 平局规则锁 `main_line`；3,460 汉字 / 12 knots / 256 路径 / 4 终态） | `01_narrative/ink/act3/3-09-lowest-notch.ink` | 19,472 | `c2ccc8a9a6b8466eead3576fc7166aa1110126e3b2a828d7726b13a80688cd39` | 本项目原创（Phase 7.2，主 Agent 写稿，待叙事顾问审读） | 项目自有 |
| NA-112 | ink 编译产物（JSON，3-09 最低的一格） | `01_narrative/ink/act3/3-09-lowest-notch.json` | 23,122 | `8cf186d8841f74e8b869954053be231660b5879810c3c745d6ea4564ac1e62ea` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-113 | 生成物：Ren'Py 脚本（3-09 最低的一格，勿手改；含 `main_line` 锁定与 4 变体） | `04_engine/renpy/low-water/game/ink_generated/a3_09.rpy` | 17,056 | `62e4d283449d4efe79204f83bc08212af3fcbf0b6089a05713518abc2096818d` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-114 | ink 叙事脚本（4-01 木牌；D-064：第四幕开篇；按 `main_line` A/B/C 在铺子门口切换来意变体；主选项 2 项：① 留下分扣子 → `place+1`（clamp 2），② 坐一会儿就走 → 无变化；6 处微选项零变量 + 手记 3 组 + `note_self` 四选一；仅 CW-01；4,044 汉字 / 11 knots / 128 路径 / 2 终态） | `01_narrative/ink/act4/4-01-wooden-sign.ink` | 19,918 | `02909484266108a8da0933dfb27e2e82561e2e0f0d859410a8d3df6027dd77aa` | 本项目原创（主 Agent 写稿，2026-12-20；待叙事顾问审读） | 项目自有 |
| NA-115 | ink 编译产物（JSON，4-01 木牌） | `01_narrative/ink/act4/4-01-wooden-sign.json` | 21,753 | `f877ae91daee131ebc3f5bd81a92ac847c88951d8c881040e136484cf0314004` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-116 | 生成物：Ren'Py 脚本（4-01 木牌，勿手改；含 `main_line` 来意变体与 `maintenance` / `place` 变体） | `04_engine/renpy/low-water/game/ink_generated/a4_01.rpy` | 17,846 | `6e2975d151c9d253b91758acb5be5522f24edde04d530693b828f55f5d7d1e25` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-117 | 音频自动处理管线（`measure` / `process` / `r1`：尾头交叉淡化无缝循环、平铺、两遍 loudnorm + 真峰值上限迭代、采样级接缝检查、报告；纯标准库 + ffmpeg/ffprobe；D-063） | `04_engine/tools/audio_pipeline.py` | 14,963 | `c57e12581d67cb4a6719a14ba074969abc00a2a832c2604053f09ce00380eb87` | 主 Agent（D-063，2026-12-20） | 项目自有代码 |
| NA-118 | 音频 R1 处理报告（NA-94 / NA-95 处理前 / 后实测、循环单位、母带尝试、sha256；D-063） | `03_audio/drafts/r1_report.json` | 3,586 | `9852b13d488d3d32ce05a2116a39db9ee6a60b688af2c5d5a8d5d9b0e4bf01b3` | `04_engine/tools/audio_pipeline.py r1` 生成（2026-12-20） | 派生自 NA-82 / NA-83 实测 |
| NA-119 | 视频草稿 · 运行期派生版（AI 生成 · 水位标尺涨水晨 5.06 s / 1280×720 / WebM VP9 静音循环；NA-81 去 AAC 音轨转码，接入 3-01《涨水》`levee_morning`） | `04_engine/renpy/low-water/game/video/bg01_gauge_morning_loop.webm` | 577,803 | `4a10d38cfc0f079aa25a37d0a15d9c69532eee67257d03e24d437aad86197983` | AI 生成（`video_generation` seedance_2.0_fast，2026-12-19；源 NA-81）+ ffmpeg libvpx-vp9 去音轨转码（2026-12-20，D-066）· demo 临时资产 · 后续打磨逐步替换 | 运行期背景（视频草稿运行期副本；非最终资产） |
| NA-120 | ink 叙事脚本（4-02 十点前；D-067：第四幕 · B 线重新谈；`main_line == "B"` 完整展开：3 主选项 ①「每天十点前发个‘在’字。我去不了也说一声。」→ `place+1`（clamp 2）②「我可能记不住。」③「一路顺风。」→ 无变化；6 微选项零变量 + 手记 3 组 + `note_self` 四选一；其他主线（A/C/空）简略背景场景：无主选项、零变量、2 微选项 + 手记 3 组；仅 CW-01；4,354 汉字 / 14 knots / B 线 192 路径 / 2 终态，非 B 线 4 路径 / 1 终态） | `01_narrative/ink/act4/4-02-ten-before.ink` | 22,370 | `ce71620e9c6b247280d8002c3409618d40c781e4257d8cc63d0baa94c1fa9e6f` | 本项目原创（主 Agent 写稿，2026-12-20；待叙事顾问审读） | 项目自有 |
| NA-121 | ink 编译产物（JSON，4-02 十点前） | `01_narrative/ink/act4/4-02-ten-before.json` | 24,315 | `11754abf8318a9dedf21ff455c097383ca82ffae60a4c689ebdd4d6fe7ee791e` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-122 | 生成物：Ren'Py 脚本（4-02 十点前，勿手改；含 main_line == "B" 完整展开与 else 简略背景、flag_sank 变体、note_self 四变体） | `04_engine/renpy/low-water/game/ink_generated/a4_02.rpy` | 20,174 | `2644f013d61b69c3c4cec9e8c4c3d9e59b072298389fe192bcdc272fd5c644cb` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-123 | ink 叙事脚本（4-03 一床被单；D-068：第四幕 · A 线重新谈——把“修理”换成“在场”；`main_line == "A"` 完整展开：3 主选项 ①「（把门打开。）姐，进来坐会儿吧。不过今天别收我屋子。」→ `exposure_A+1`（clamp 3）→ c_yes（沈青坐门口小板凳、不问表、只问“最近怎么样”；表先不贴；“这周就见这一次吧”）；②「（把门打开。）……也还好。」→ 无变化 → c_deflect；③「（手放在门把上，没有拧。）……我没事。被单你放门口吧。」→ `maintenance+1`（clamp 5）→ c_closed（隔门，不显示立绘）；6 微选项零变量 + 手记 3 组 + `note_self` 四选一 + `maintenance>=4` / `accuracy_A>=2` 叙述变体；其他主线（B/C/空）简略背景场景：无主选项、零变量、3 微选项 + 手记 3 组；CW-01 + CW-04；5,455 汉字 / 12 knots / 19 choices；A 线 192 路径 / 3 终态，非 A 线 8 路径 / 1 终态） | `01_narrative/ink/act4/4-03-sheet.ink` | 27,344 | `69fe5bea37d1901b3c9608db204c81d0904442e01bb806782c622b6904a4f7d2` | 本项目原创（主 Agent 写稿，2026-12-20；待叙事顾问审读） | 项目自有 |
| NA-124 | ink 编译产物（JSON，4-03 一床被单） | `01_narrative/ink/act4/4-03-sheet.json` | 28,049 | `aa73470abe847364d4ea63d0f4152ac88fa180c643ffa08455ebb690c35d9619` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-125 | 生成物：Ren'Py 脚本（4-03 一床被单，勿手改；含 main_line == "A" 完整展开与 else 简略背景、maintenance>=4 / accuracy_A>=2 变体、note_self 四变体） | `04_engine/renpy/low-water/game/ink_generated/a4_03.rpy` | 23,866 | `60b427badc5e58a9b2cc5e73fe9bd87069a34f8b8f1538f0e13db3d4afa537af` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |

---


### 1.5 D-069 AI 素材扩充包与第四幕 4-04《工作台》（NA-126 ～ NA-165；全 AI 生成 · demo 临时资产 · 后续打磨逐步替换）

> **口径（D-060 / D-069）**：用户确认 demo 完全使用 AI 素材与 AI 制作，不设人工画师 / 配音 / 混音，后续打磨逐步替换。本节全部运行期素材均为 2026-12-20 由主 Agent 在本机生成 / 处理：静帧 `image_gen`（seedream_5.5），微动视频为静帧经 `ffmpeg` 正弦微推拉程序化生成（**非生成式视频**；未调用 `video_generation`），BGM / 环境 / 音效 / 角色语音由 `text_to_music` / `text_to_audio_plus` 生成并经 `audio_pipeline.py` 或 `ffmpeg loudnorm` 处理；不涉及真实人物肖像、不克隆真人声音、不模仿受版权保护风格。原始文件归档 `~/LowWaterAssets/art_src/asset-pack-v1/` 与 `~/LowWaterAssets/audio_src/asset-pack-v1/`（含 `urls.txt`），不进 Git。
> **BGM-C《低水位夜》未产出**：`text_to_music` 请求被平台版权相似性检查拦截并明确提示不要重试；未重试、未改词绕过。夜戏改用 `amb_night_low_draft.mp3` 铺底 + BGM-A《低水位日常》。
> **语音**：7 条为虚构合成音色（林秀兰 / 许野），默认开启、可在设置里单独关闭（SET-22）；关闭后不影响字幕与流程。语音挂在对应台词 knot 开头（该 knot 第一句即对应台词）；4-02 许野「每天十点前……」在 4 段叙述之后才出现，改由 `config.all_character_callbacks` 按台词原文触发。
> **接入**：`scene_visuals.rpy`（NA-99）重写映射：a1_01/a1_07/a3_06→bg_dike_morning，a1_05/a2_02/a2_06→bg_tailor_open，a1_06/a2_05/a3_07→bg_sister_home，a2_01→bg_room_night，a2_03→bg_street_rain，a2_07/a4_02→bg_alley_night，a3_04→bg_tailor_closed，a4_04→bg_tailor_workbench，3-09 起始纸面、`dike` 起→bg_dike_dusk；林秀兰立绘 1-05 / 2-02 / 2-06 / 3-04 开门支 / 4-01 `inside` 起 / 4-04 / 2-09 `w_c`，许野立绘 4-02 `b_stall` / `n_walk` / `n_door`。`audio_layers.rpy`（NA-160）场景映射见文件头注释。

| ID | 类型 | 路径 | 大小（bytes） | SHA-256 | 来源 / 作者 | 授权 |
|---|---|---|---|---|---|---|
| NA-126 | ink 叙事脚本（4-04 工作台；D-069：第四幕 · C 线 C-3；`main_line == "C"` 完整展开：主选项 ①「我想接。一周来三天行吗？」需 `place >= 1 or exposure_C >= 2` → `flag_c3_took = true`、`place + 1`（clamp 2），②「我想想。」③「我不行。」无变化；门槛不达标收缩旁白只显 ②③；6 微选项 + 手记 3 组 + `note_self` 四选一；非 C 线 `n_arrive` / `n_back` 简略背景零变量；仅 CW-01；4,235 汉字 / 11 knots） | `01_narrative/ink/act4/4-04-workbench.ink` | 22,272 | `e473a1244a20f5241e85da97bd02c72ea8ce3c3a338d2c795dd644e2851641f2` | 本项目原创（主 Agent，2026-12-20，D-069） | 项目自有 |
| NA-127 | ink 编译产物（JSON，4-04 工作台） | `01_narrative/ink/act4/4-04-workbench.json` | 24,474 | `a303b764ce6dbfb407426a8d6c315215d14a4fdb195e080647f2378e0cf3e733` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-128 | 生成物：Ren'Py 脚本（4-04 工作台，勿手改；含 `main_line == "C"` 完整展开与 else 简略背景、门槛收缩、`flag_c3_took` 变体、`note_self` 四变体） | `04_engine/renpy/low-water/game/ink_generated/a4_04.rpy` | 19,148 | `dbe23b487599c8131e1df5ca2ce5f62be4d373e5e619bc392f3950b2f927bfc8` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-129 | 生成物：4-04 编译元数据（knots / choices / vars / 字数统计） | `04_engine/renpy/low-water/game/ink_generated/a4_04.meta.json` | 437 | `2140d393b20f492f3f180e62be9134ed3a70a03aecd1e5d25fb0e8ab1df69492` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-130 | BG-01a 安澜堤·晨（原图 2047×1152 → 运行期 1920×1080 PNG）（AI 生成 · demo 临时资产 · 后续打磨逐步替换） | `04_engine/renpy/low-water/game/images/bg/bg_01_dike_morning.png` | 3,054,441 | `43c2e48000ee4c512958ce39c656e2e96ec4831e54374c1195451fbbf8eed6a9` | `image_gen`（seedream_5.5，2026-12-20；原图归档 `~/LowWaterAssets/art_src/asset-pack-v1/bg_01_dike_morning.png`；参考 URL https://aka.doubaocdn.com/s/UudSLrfYTz） | AI 生成 · 临时运行期资产 |
| NA-131 | BG-01b 安澜堤·暮（1920×1080 PNG）（AI 生成 · demo 临时资产 · 后续打磨逐步替换） | `04_engine/renpy/low-water/game/images/bg/bg_01_dike_dusk.png` | 2,796,078 | `ffb5c7db72b27699fc147982679567cc742590c7a4992c650966e40b2d4ce3eb` | `image_gen`（seedream_5.5，2026-12-20；参考 URL https://aka.doubaocdn.com/s/S3vccCMAVN） | AI 生成 · 临时运行期资产 |
| NA-132 | BG-04 洪闸巷 5 号楼出租屋·夜（1920×1080 PNG）（AI 生成 · demo 临时资产 · 后续打磨逐步替换） | `04_engine/renpy/low-water/game/images/bg/bg_04_room_night.png` | 2,492,189 | `cd55567cc69aa73329e795789638dc2f8d2fd2e8d54636a6cc657809debe7f3b` | `image_gen`（seedream_5.5，2026-12-20；参考 URL https://aka.doubaocdn.com/s/40QGOhNd2G） | AI 生成 · 临时运行期资产 |
| NA-133 | BG-05b 洪闸巷·夜 + 炒粉摊热气（1920×1080 PNG）（AI 生成 · demo 临时资产 · 后续打磨逐步替换） | `04_engine/renpy/low-water/game/images/bg/bg_05_alley_night.png` | 2,683,123 | `6585add166fe36aed59db5471b15a372e226b2daad66290575ebf703ea305c80` | `image_gen`（seedream_5.5，2026-12-20；参考 URL https://aka.doubaocdn.com/s/wW6u9KMOJG） | AI 生成 · 临时运行期资产 |
| NA-134 | BG-07b 堤下街·雨（1920×1080 PNG）（AI 生成 · demo 临时资产 · 后续打磨逐步替换） | `04_engine/renpy/low-water/game/images/bg/bg_07_street_rain.png` | 2,793,110 | `d2e5848e1c651c16f37be4918a2532851c2fcadf9a9b403051acb4bdaa24aff0` | `image_gen`（seedream_5.5，2026-12-20；参考 URL https://aka.doubaocdn.com/s/mRqWgtQVeg） | AI 生成 · 临时运行期资产 |
| NA-135 | BG-08b 秀兰裁缝铺·关门（木牌“今日休息”，1920×1080 PNG）（AI 生成 · demo 临时资产 · 后续打磨逐步替换） | `04_engine/renpy/low-water/game/images/bg/bg_08_tailor_closed.png` | 3,100,378 | `d28c26e49c3f78222fd0a8e124f1c509c7b84b588ae2f2980a2512fabe1cb724` | `image_gen`（seedream_5.5，2026-12-20；参考 URL https://aka.doubaocdn.com/s/xUbixpbEgD） | AI 生成 · 临时运行期资产 |
| NA-136 | BG-08c 秀兰裁缝铺·工作台（1920×1080 PNG）（AI 生成 · demo 临时资产 · 后续打磨逐步替换） | `04_engine/renpy/low-water/game/images/bg/bg_08_tailor_workbench.png` | 2,776,262 | `e10224cb1e5051ab4b5a29b01a5bb118d7540ca240884cc1c7bc4e2e263b2c57` | `image_gen`（seedream_5.5，2026-12-20；参考 URL https://aka.doubaocdn.com/s/m3IcR2Lvv7） | AI 生成 · 临时运行期资产 |
| NA-137 | BG-09 姐姐家客厅兼餐厅（1920×1080 PNG）（AI 生成 · demo 临时资产 · 后续打磨逐步替换） | `04_engine/renpy/low-water/game/images/bg/bg_09_sister_home.png` | 2,712,711 | `8771118c90abbf80ddee08289f73a3e666160abeda5489c587d5ad667475e47e` | `image_gen`（seedream_5.5，2026-12-20；参考 URL https://aka.doubaocdn.com/s/azjpDyIwVx） | AI 生成 · 临时运行期资产 |
| NA-138 | 林秀兰半身立绘 · calm（透明底 PNG 900×1350；AI 生成 · demo 临时资产 · 后续打磨逐步替换） | `04_engine/renpy/low-water/game/images/chars/ch_linxiulan_calm.png` | 1,323,321 | `8300d19a9892be3fdaef910379acd2ea18c7a36a2910b1a56b7ad94681479e04` | `image_gen`（seedream_5.5，2026-12-20；原图 1330×1773 RGBA 归档 `~/LowWaterAssets/art_src/asset-pack-v1/`，裁剪缩放 900×1350；参考 URL https://aka.doubaocdn.com/s/wQNJSc4uVr） | AI 生成 · 临时运行期资产；虚构角色 |
| NA-139 | 许野半身立绘 · calm（透明底 PNG 900×1350；AI 生成 · demo 临时资产 · 后续打磨逐步替换） | `04_engine/renpy/low-water/game/images/chars/ch_xuye_calm.png` | 1,224,158 | `8d9cefa86f6a2cde70976d367a4e6eedadd1d1d645e6824187c97fae598c440e` | `image_gen`（seedream_5.5，2026-12-20；原图归档同上，裁剪缩放 900×1350；参考 URL https://aka.doubaocdn.com/s/kn9NdWsWXW） | AI 生成 · 临时运行期资产；虚构角色 |
| NA-140 | BG-01a 安澜堤·晨微动循环（5.0 s / 1280×720 / 24 fps / VP9 静音）；AI 生成 · demo 临时资产 · 后续打磨逐步替换 | `04_engine/renpy/low-water/game/video/bg01_dike_morning_loop.webm` | 330,521 | `19a72d79864de33682796e04f61d93fb1b3d7befde2e4f07f2a764b609c11616` | `ffmpeg` 对 NA-130 静帧做正弦微推拉（程序化微动，非生成式视频）；派生自 NA-130 | AI 生成派生 · 临时运行期资产 |
| NA-141 | BG-01b 安澜堤·暮微动循环（5.0 s / 1280×720 / VP9 静音）；AI 生成 · demo 临时资产 · 后续打磨逐步替换 | `04_engine/renpy/low-water/game/video/bg01_dike_dusk_loop.webm` | 219,017 | `b45cf70531e3671b092c44ca522f67c48f49e2f046ea51b9ae48466b53c02a4d` | `ffmpeg` 对 NA-131 派生；程序化微动 | AI 生成派生 · 临时运行期资产 |
| NA-142 | BG-05b 洪闸巷·夜微动循环（5.0 s / 1280×720 / VP9 静音）；AI 生成 · demo 临时资产 · 后续打磨逐步替换 | `04_engine/renpy/low-water/game/video/bg05_alley_night_loop.webm` | 121,113 | `ad02fda782a6b3dc3c86f997c98a3c0b9d73ba9dc85af91b1bafcc6a4c59f3c0` | `ffmpeg` 对 NA-133 派生；程序化微动 | AI 生成派生 · 临时运行期资产 |
| NA-143 | BG-07b 堤下街·雨微动循环（5.0 s / 1280×720 / VP9 静音）；AI 生成 · demo 临时资产 · 后续打磨逐步替换 | `04_engine/renpy/low-water/game/video/bg07_street_rain_loop.webm` | 201,440 | `778e334878737b4cf0ee38629732c97d8ed11e1b9238d3fb73532c6962a4c422` | `ffmpeg` 对 NA-134 派生；程序化微动 | AI 生成派生 · 临时运行期资产 |
| NA-144 | BG-08b 裁缝铺关门微动循环（5.0 s / 1280×720 / VP9 静音）；AI 生成 · demo 临时资产 · 后续打磨逐步替换 | `04_engine/renpy/low-water/game/video/bg08_tailor_closed_loop.webm` | 281,571 | `2d24a1635c5d3c2bd481212f355afbeed5cb8e361b39f16a84d0119aeb1f0161` | `ffmpeg` 对 NA-135 派生；程序化微动 | AI 生成派生 · 临时运行期资产 |
| NA-145 | BG-08c 裁缝铺工作台微动循环（5.0 s / 1280×720 / VP9 静音）；AI 生成 · demo 临时资产 · 后续打磨逐步替换 | `04_engine/renpy/low-water/game/video/bg08_workbench_loop.webm` | 204,466 | `59627c3d9e3da234ff95524ab061c80b2d491524f416a8d40092f6fe905da64e` | `ffmpeg` 对 NA-136 派生；程序化微动 | AI 生成派生 · 临时运行期资产 |
| NA-146 | BGM-B《关系》草稿（59.4 s 循环 / −19.9 LUFS / TP −3.4 dBFS / 44.1 kHz 立体声 MP3）；AI 生成 · demo 临时资产 · 后续打磨逐步替换，可 SET-21 关闭 | `04_engine/renpy/low-water/game/audio/drafts/bgm_rel_b_draft.mp3` | 1,150,033 | `13fcb32c8c81f4714fa03468fdbdfbc3130db7b073272bca50379816cf831ae1` | `text_to_music` 生成 60 s m4a（原档 `~/LowWaterAssets/audio_src/asset-pack-v1/`）→ `audio_pipeline.py process --kind bgm --loop-crossfade 0.6 --min-duration 0 --target-i -20`（2026-12-20） | AI 生成 · 临时运行期占位，非最终配乐 |
| NA-147 | 环境循环 · 裁缝铺（无缝循环 MP3）；AI 生成 · demo 临时资产 · 后续打磨逐步替换，可 SET-21 关闭 | `04_engine/renpy/low-water/game/audio/drafts/amb_tailor_draft.mp3` | 500,320 | `484a17d15b7b08f0e3a782d807ef90d7c61b1180a983fbd0f5248f612b800826` | `text_to_audio_plus` 生成 → `audio_pipeline.py process --kind amb --loop-crossfade 0.35 --min-duration 0 --target-i -22` | AI 生成 · 临时运行期占位，非最终配乐 |
| NA-148 | 环境循环 · 洪闸巷夜（无缝循环 MP3）；AI 生成 · demo 临时资产 · 后续打磨逐步替换，可 SET-21 关闭 | `04_engine/renpy/low-water/game/audio/drafts/amb_alley_night_draft.mp3` | 634,221 | `f9cc1d313ccf5368c281c52b0576c1350a311ee7fe12af4deecd102939f24603` | 同上 | AI 生成 · 临时运行期占位，非最终配乐 |
| NA-149 | 环境循环 · 安澜堤江风（无缝循环 MP3）；AI 生成 · demo 临时资产 · 后续打磨逐步替换，可 SET-21 关闭 | `04_engine/renpy/low-water/game/audio/drafts/amb_dike_wind_draft.mp3` | 613,006 | `f8396f997abc625081e2f5674ab726b259ad9b96fdf52cee6c43bd4c03a953ef` | 同上 | AI 生成 · 临时运行期占位，非最终配乐 |
| NA-150 | 环境循环 · 低水位夜（30 s，首次下载被截断为 6.3 s 已续传修复；无缝循环 MP3；BGM-C 被拦截后夜戏铺底）；AI 生成 · demo 临时资产 · 后续打磨逐步替换，可 SET-21 关闭 | `04_engine/renpy/low-water/game/audio/drafts/amb_night_low_draft.mp3` | 598,204 | `29cbdf6ddff9c93598df2be20966225649ee4c628bc4d47068ac6f02c2331dd1` | 同上 | AI 生成 · 临时运行期占位，非最终配乐 |
| NA-151 | 音效 · 缝纫机踏板（4.0 s MP3）；AI 生成 · demo 临时资产 · 后续打磨逐步替换，可 SET-21 关闭 | `04_engine/renpy/low-water/game/audio/drafts/sfx_sewing_draft.mp3` | 65,245 | `a9b42915bb093b1c4bc0af7556133354bc06c1c1b4e9bd03ac06962d45b9ad89` | `text_to_audio_plus` 生成 → `ffmpeg loudnorm I=-20:TP=-3` 转 MP3 | AI 生成 · 临时运行期占位，非最终配乐 |
| NA-152 | 音效 · 扣子/铁皮盒（1.86 s MP3）；AI 生成 · demo 临时资产 · 后续打磨逐步替换，可 SET-21 关闭 | `04_engine/renpy/low-water/game/audio/drafts/sfx_buttons_draft.mp3` | 30,973 | `12160a7dd2f472252608e5a683db0feba6940626d6f52a040f641e07c7655bec` | 同上 | AI 生成 · 临时运行期占位，非最终配乐 |
| NA-153 | 林秀兰语音草稿：「铺子我盘给隔壁了，月底交钥匙。」（4.52 s）；AI 合成虚构音色，不克隆真人 · demo 临时资产 · 后续打磨逐步替换，可 SET-22 关闭 | `04_engine/renpy/low-water/game/audio/voice/v_lin_a404_offer.mp3` | 55,215 | `639a1178c8b9243ac14b8905021b51bf5ed5fd147cc74a728b56ae0c811415d6` | `text_to_audio_plus`（2026-12-20；原档 `~/LowWaterAssets/audio_src/asset-pack-v1/`）→ `ffmpeg loudnorm I=-18:TP=-2` 单声道 96k MP3 | AI 生成 · 虚构合成音色，不涉真人声音 |
| NA-154 | 林秀兰语音草稿：「三天就三天。周一、周三、周五。」（9.09 s）；AI 合成虚构音色，不克隆真人 · demo 临时资产 · 后续打磨逐步替换，可 SET-22 关闭 | `04_engine/renpy/low-water/game/audio/voice/v_lin_a404_take.mp3` | 110,072 | `6cb1629919910f83dc6df01e6b1ccdc36b8c2109bef56eb615306abd0ff93013` | `text_to_audio_plus`（2026-12-20；原档 `~/LowWaterAssets/audio_src/asset-pack-v1/`）→ `ffmpeg loudnorm I=-18:TP=-2` 单声道 96k MP3 | AI 生成 · 虚构合成音色，不涉真人声音 |
| NA-155 | 林秀兰语音草稿：「行。你回去想。月底前给我个话。」（4.8 s）；AI 合成虚构音色，不克隆真人 · demo 临时资产 · 后续打磨逐步替换，可 SET-22 关闭 | `04_engine/renpy/low-water/game/audio/voice/v_lin_a404_think.mp3` | 58,350 | `e8d45c0bd5646c6cda896683142d94684eeef861c3182661d5af4d5383a984c2` | `text_to_audio_plus`（2026-12-20；原档 `~/LowWaterAssets/audio_src/asset-pack-v1/`）→ `ffmpeg loudnorm I=-18:TP=-2` 单声道 96k MP3 | AI 生成 · 虚构合成音色，不涉真人声音 |
| NA-156 | 林秀兰语音草稿：「不行就不行。这不丢人。」（4.8 s，与 think 不同文件）；AI 合成虚构音色，不克隆真人 · demo 临时资产 · 后续打磨逐步替换，可 SET-22 关闭 | `04_engine/renpy/low-water/game/audio/voice/v_lin_a404_decline.mp3` | 58,350 | `df35ef36d148503599cc6cfc8ab05b33cd6fd9e56d0454e7426e8558abef9177` | `text_to_audio_plus`（2026-12-20；原档 `~/LowWaterAssets/audio_src/asset-pack-v1/`）→ `ffmpeg loudnorm I=-18:TP=-2` 单声道 96k MP3 | AI 生成 · 虚构合成音色，不涉真人声音 |
| NA-157 | 林秀兰语音草稿：「这个月不太好。别站着。进来喝口水。」（5.88 s）；AI 合成虚构音色，不克隆真人 · demo 临时资产 · 后续打磨逐步替换，可 SET-22 关闭 | `04_engine/renpy/low-water/game/audio/voice/v_lin_a304_open.mp3` | 71,516 | `0181a6a297439ed285dba345e24cb5f23a2920bd1ac33ff3a4edd4526f7f3af5` | `text_to_audio_plus`（2026-12-20；原档 `~/LowWaterAssets/audio_src/asset-pack-v1/`）→ `ffmpeg loudnorm I=-18:TP=-2` 单声道 96k MP3 | AI 生成 · 虚构合成音色，不涉真人声音 |
| NA-158 | 许野语音草稿：「每天十点前，你发我一个‘在’字。我回你一个‘嗯’。别的什么都不用说。」（7.77 s；按台词原文回调触发）；AI 合成虚构音色，不克隆真人 · demo 临时资产 · 后续打磨逐步替换，可 SET-22 关闭 | `04_engine/renpy/low-water/game/audio/voice/v_xu_a402_rule.mp3` | 94,085 | `96eb27ed3d0df8bc418f9686e5003998c9a182a0af231c2183256663ef7c4f98` | `text_to_audio_plus`（2026-12-20；原档 `~/LowWaterAssets/audio_src/asset-pack-v1/`）→ `ffmpeg loudnorm I=-18:TP=-2` 单声道 96k MP3 | AI 生成 · 虚构合成音色，不涉真人声音 |
| NA-159 | 林秀兰语音草稿：「好什么好。就那么过。」（4.2 s）；AI 合成虚构音色，不克隆真人 · demo 临时资产 · 后续打磨逐步替换，可 SET-22 关闭 | `04_engine/renpy/low-water/game/audio/voice/v_lin_a206_now.mp3` | 51,140 | `f05dc01c881483b667bebafb11623a7578acac5f7978b950da7ccb79b6228559` | `text_to_audio_plus`（2026-12-20；原档 `~/LowWaterAssets/audio_src/asset-pack-v1/`）→ `ffmpeg loudnorm I=-18:TP=-2` 单声道 96k MP3 | AI 生成 · 虚构合成音色，不涉真人声音 |
| NA-160 | 音频分层与语音系统（BGM-A/B、5 条环境循环、2 条 SFX、7 条语音 cue + 按台词原文触发回调、voice_ai 通道、lw_draft_voice_enabled、雨声切换修复） | `04_engine/renpy/low-water/game/systems/audio_layers.rpy` | 14,973 | `081b6c70f4cf5b14aee9f6c6ead3d291c9db1bdadf4409f47c7af2cb1ea999e2` | 主 Agent（2026-12-20，D-069） | 项目自有 |
| NA-161 | 无障碍与设置（SET-22「角色语音草稿」；AI 标注说明；D-074：`lw_apply_accessibility()` 同步历史屏 `history_text` / `history_name_text` 字体、字号、行距——100% 24 / 20 px、175% 42 / 35 px） | `04_engine/renpy/low-water/game/systems/accessibility.rpy` | 13,690 | `b81123191d9d4895358fab3664156559ebbe800bf85773117682346b6fd96a51` | 主 Agent（2026-12-20，D-069） | 项目自有 |
| NA-162 | 试读流程（33 场景；七结局卡；结束屏求助资源；D-074：`LW_ENDING_E0_TAIL_LINES` 三尾台词（A/B/C），`lw_ending_card_data()` 对 E-0 按 `ending_tail` 换台词；「继续」按钮 `xminimum 280`） | `04_engine/renpy/low-water/game/systems/reading_flow.rpy` | 25,104 | `9d799c1a94ad2422c1ea4b039217fda554817779d8212623d1f1cb67a7125970` | 主 Agent（2026-12-20，D-069） | 项目自有 |
| NA-163 | 自动化测试（适配 t30/t31/t37；t42～t45；t46～t62 4-05～4-08 / 结局卡 / 求助资源 / 静音；D-074：t60 强化 7 张结局卡标题全量 + E-0 三尾台词断言；新增 t63 阅读体验走查；64 testcase） | `04_engine/renpy/low-water/game/testcases.rpy` | 150,530 | `ffd32bab4d1fd100ef4ec13c1214f2105baca21a4811c45417acc1ff7eb98773` | 主 Agent（2026-12-20，D-069） | 项目自有 |
| NA-164 | ink 编译脚本（SCENES 增 `a4_04`） | `04_engine/tools/ink_build.mjs` | 9,586 | `607648aca971b0cfde38bcf017230677ab6f01ec035c9c08b1f2b08f5728d0d1` | 主 Agent（2026-12-20，D-069） | 项目自有；工具脚本 |
| NA-165 | ink 路径走查脚本（4-04 接入；C 线门槛 / 非 C 线分流） | `04_engine/tools/ink_paths.mjs` | 4,130 | `af26f4b50c9d3621fef7725d6e051299c25db3faa6cfaa2cb727245c74a7f03d` | 主 Agent（2026-12-20，D-069） | 项目自有；工具脚本 |


### 1.6 D-070 / D-071 纸面 UI 主题与第四幕 4-05《接住 / 没有发生》（NA-166 ～ NA-178；全 AI 生成 · demo 临时资产 · 后续打磨逐步替换）

> **口径（D-060 / D-071）**：用户确认 demo 完全使用 AI 素材与 AI 制作，不设人工画师 / 配音 / 混音，后续打磨逐步替换。本节新增运行期素材均为 2026-12-20 由主 Agent 在本机生成 / 处理：BG-10 公交站静帧 `image_gen`（seedream_5.5），微动循环为静帧经 `ffmpeg zoompan` 程序化生成（**非生成式视频**；未调用 `video_generation`）；3 条核心语音与雨伞 SFX 为 `text_to_audio_plus` 合成（虚构合成音色 / 虚构环境声，不克隆真人）。
> **语音**：3 条核心台词（A 沈青 / B 许野 / C 林秀兰）默认开启、可在设置里单独关闭（SET-22）；关闭后不影响字幕与流程。按「」原文由 `audio_layers.rpy` 的 `LW_VOICE_TEXT_CUES` 回调触发；仅接住版出现该台词，X 版不会播放。
> **画面 / 音频接入**：`scene_visuals.rpy`（NA-99）新增 `bg_bus_stop_rain`（`Movie` 微动循环）与 `a4_05` 映射：`a_start` / `a_caught` 沈青 `warm` + 公交站；`ax_start` / `ax_tail` 公交站无立绘；`a_tail` → `bg_room_night` 隐藏沈青；`b_start` / `bx_start` / `b_tail` / `bx_tail` 许野 `calm`；`c_start` / `c_tail` / `cx_work` / `cx_pass` 林秀兰 `calm`；`cx_tail` 隐藏林秀兰；`scene_end` 回纸面底；`audio_layers.rpy`（NA-160）新增 `sfx_rain_umbrella`、`a4_05` → BGM-B、`LW_AUDIO_AMBIENCE_LABELS`（`a_start` / `ax_start` → `amb_rain`；`b_start` / `bx_start` → `amb_alley_night`；`c_start` / `cx_work` / `cx_pass` → `amb_tailor`）与 3 条语音 cue。
> **纸面 UI（D-070）**：`systems/ui_styles.rpy`（NA-176）新增 `lw_choice_on_paper()`；`screens.rpy`（NA-177）主菜单改纸面左侧 286 px 纸带 + 112 号宋体「低水位」+ 副标语 + 动态 `config.version` / 最新场景 / 场景总数 + 低水位线；`game_menu` 左侧 280 px 纸带、宋体 44 号青绿标题；选项框 `xminimum 440 / xmaximum 720`、纸色半透明 `#F4EFE3DC`（hover `#DCCBA4F5`）、纸面场景居中、有背景图时左对齐 `xoffset 56`；对话窗 `#F1ECE2F0`；快捷栏纸色底条 `#F4EFE3D6` + 18 px；确认框纸面化「确定 / 取消」；存档 / 读取 / 偏好设置 / 历史 / 关于等标准界面中文化。`gui.rpy`（NA-178）更新调色板后 Ren'Py 自动重生成 20 张 `game/gui/*.png` 模板图（旧默认墨绿 / 黑色模板不再使用）。
> **资产原档**：`~/LowWaterAssets/art_src/asset-pack-v2/`（BG-10 原图与 WebM）、`~/LowWaterAssets/audio_src/asset-pack-v2/`（3 条语音 WAV/MP3 与雨伞 SFX WAV/MP3），不进 Git 主库。

| ID | 类型 | 路径 | 大小（bytes） | SHA-256 | 来源 / 作者 | 授权 |
|---|---|---|---|---|---|---|
| NA-166 | ink 叙事脚本（4-05 接住 / 没有发生；D-071：第四幕 · E-0 触发点；`scene_start` 入口判定 A/B/C 接住版 vs X 版并写 `flag_e0_happened` / `e0_tail`；A《站台》/ B《炒粉摊》/ C《缝纫机》/ A-X《错过的站台》/ B-X / C-X（`cx_work` / `cx_pass`）；每版 1 次 3 项零变量回应 + 接住版 4 处 / X 版 2 处微选项 + 手记 3 组 + `note_self`；不改写任何轴、`place`、`main_line`；落点「水位没有变。她知道自己在哪儿了。」） | `01_narrative/ink/act4/4-05-the-catch.ink` | 40,350 | `9c9dfb3fbdfcd80d332e9377f12e4321325201d130b8cf984294cc46ab2f110e` | 本项目原创（主 Agent，2026-12-20，D-071） | 项目自有 |
| NA-167 | ink 编译产物（JSON，4-05 接住 / 没有发生） | `01_narrative/ink/act4/4-05-the-catch.json` | 48,281 | `56a022596cdc7e7e77fb8ebfe8dc6eca544610f03b8a693f739b47106a98d8ec` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-168 | 生成物：Ren'Py 脚本（4-05 接住 / 没有发生，勿手改；17 knots / 15 可玩节点，E-0 入口路由与 A/B/C/X 全变体） | `04_engine/renpy/low-water/game/ink_generated/a4_05.rpy` | 36,960 | `d49701f9483f5bec1cadd3f4f3c7dad6a03ce69a0a9880734f798b3659542f1c` | `04_engine/tools/ink_build.mjs` 由 NA-166 生成 | 派生自 NA-166 |
| NA-169 | 生成物：4-05 编译元数据（knots / cw / sha256） | `04_engine/renpy/low-water/game/ink_generated/a4_05.meta.json` | 534 | `da3c4078ac1d62004490bc7bc3a2374f2f1c6fbbbfa3ece4c712b6640ef99eac` | `04_engine/tools/ink_build.mjs` 生成 | 派生自 NA-166 |
| NA-170 | BG-10 堤下街口公交站·傍晚小雨（1920×1080 PNG；A 线接住版 / A-X / 4-05 开场；AI 生成 · demo 临时资产 · 后续打磨逐步替换） | `04_engine/renpy/low-water/game/images/bg/bg_10_bus_stop_rain.png` | 2,421,901 | `31f51c219be967d4f5e87bcf3cc213f6eb7804e8dd194985c301b8ecb3e316e0` | `image_gen`（seedream_5.5，2026-12-20；原图 2047×1152 归档 `~/LowWaterAssets/art_src/asset-pack-v2/bg_10_bus_stop_rain_orig.png`；参考 URL https://aka.doubaocdn.com/s/EUkiamUvJz） | AI 生成 · 临时运行期资产 |
| NA-171 | BG-10 公交站小雨微动循环（5.0 s / 1280×720 / 24 fps / VP9 静音；AI 生成 · demo 临时资产 · 后续打磨逐步替换） | `04_engine/renpy/low-water/game/video/bg10_bus_stop_rain_loop.webm` | 289,804 | `f36d9905e88367a9c9f9019458c3aee9eec82bd68a08cabb9e29ceab38ae749f` | `ffmpeg` 对 NA-170 静帧做正弦微推拉（程序化微动，非生成式视频）；派生自 NA-170；原档归档 `~/LowWaterAssets/art_src/asset-pack-v2/` | AI 生成派生 · 临时运行期资产 |
| NA-172 | 沈青语音草稿（4-05A）：「你不想说就不说。我送你到巷口，到了你上去，我在这儿站一会儿再走。」（9.04 s）；AI 合成虚构音色，不克隆真人 · demo 临时资产 · 后续打磨逐步替换，可 SET-22 关闭 | `04_engine/renpy/low-water/game/audio/voice/v_shen_a405_catch.mp3` | 109,445 | `dcfb149b83476081d0040e8958f7a919530473a43621c9c0712004cadca739a8` | `text_to_audio_plus`（2026-12-20；原档 WAV 及 mp3 归档 `~/LowWaterAssets/audio_src/asset-pack-v2/`；loudnorm I=-16:TP=-1.5:LRA=11，44.1 kHz 单声道 96k MP3；参考 URL: https://aka.doubaocdn.com/s/oeDF6HRUOm） | AI 生成 · 临时运行期资产；虚构角色 |
| NA-173 | 许野语音草稿（4-05B）：「你姐那些话，你听不进去就不听。可你要是哪天自己的话也听不进去了，记得跟我说一声。我不劝你，我就陪你骂两句。」（12.806 s）；AI 合成虚构音色，不克隆真人 · demo 临时资产 · 后续打磨逐步替换，可 SET-22 关闭 | `04_engine/renpy/low-water/game/audio/voice/v_xu_a405_catch.mp3` | 154,585 | `7762732aa02f6736f5e32b9060301f5ba0bf105c9f7a5887f7b1e9757efe47c2` | `text_to_audio_plus`（2026-12-20；原档 WAV 及 mp3 归档 `~/LowWaterAssets/audio_src/asset-pack-v2/`；loudnorm I=-16:TP=-1.5:LRA=11，44.1 kHz 单声道 96k MP3；参考 URL: https://aka.doubaocdn.com/s/V4fsJwLmSP） | AI 生成 · 临时运行期资产；虚构角色 |
| NA-174 | 林秀兰语音草稿（4-05C）：「你不用好起来，我才能叫你。你不好，也可以来。」（4.563 s）；AI 合成虚构音色，不克隆真人 · demo 临时资产 · 后续打磨逐步替换，可 SET-22 关闭 | `04_engine/renpy/low-water/game/audio/voice/v_lin_a405_catch.mp3` | 55,529 | `a4c32752b86a921a409a103c4459f8d9ced725d0f0d1477ef839fcd7000931ae` | `text_to_audio_plus`（2026-12-20；原档 WAV 及 mp3 归档 `~/LowWaterAssets/audio_src/asset-pack-v2/`；loudnorm I=-16:TP=-1.5:LRA=11，44.1 kHz 单声道 96k MP3；参考 URL: https://aka.doubaocdn.com/s/tigwTeTpXz） | AI 生成 · 临时运行期资产；虚构角色 |
| NA-175 | 音效 · 雨落伞面（3.48 s MP3；4-05A `a_caught`）；AI 生成 · demo 临时资产 · 后续打磨逐步替换，可 SET-21 关闭 | `04_engine/renpy/low-water/game/audio/drafts/sfx_rain_umbrella_draft.mp3` | 42,676 | `9387bfe33b95f74c473f05de4a5eee2d64cc0d09b8b1a4c4174e4a59a2443ef7` | `text_to_audio_plus`（2026-12-20；原档归档 `~/LowWaterAssets/audio_src/asset-pack-v2/sfx_rain_umbrella.wav`；loudnorm I=-20:TP=-3:LRA=7；参考 URL https://aka.doubaocdn.com/s/Qtm9ooUA9b） | AI 生成 · 临时运行期占位，非最终音效 |
| NA-176 | 界面样式（新增 `lw_choice_on_paper()` 与纸面主题色板常量：主菜单 / 标准菜单纸带、分隔线、青绿标题、墨色正文、选项纸 / hover） | `04_engine/renpy/low-water/game/systems/ui_styles.rpy` | 2,551 | `4ccb76c7efe9b621fbba8d7c9dffdf4145554c50aa16c16196677f35549240f9` | 主 Agent（2026-12-20，D-070） | 项目自有 |
| NA-177 | 界面脚本（screens.rpy：纸面主菜单与标准菜单；选项 440–720 px 纸色半透明；对话窗纸色；D-074：`quick_menu` 双组分隔 + 统一 19 px + 纸色底条 `#F4EFE3E6`；触屏 `quick_menu` 中文化并补静音；`history_window` 自适应 + `bottom_padding 4`） | `04_engine/renpy/low-water/game/screens.rpy` | 46,726 | `c3799bb00c03f926e196fddb5c6f70e9bea27fa50f74c05762f12d555b496316` | 主 Agent（2026-12-20，D-070） | 项目自有 |
| NA-178 | 全局界面参数（gui.rpy：纸面配色与重生成模板图 20 张；D-074：`history_height = None`（含 small variant）、`history_spacing = gui.scale(14)`） | `04_engine/renpy/low-water/game/gui.rpy` | 17,719 | `63693b63b736bffdfbd9da5a38a9c8df7875847b1963f6909efdfc5255414138` | 主 Agent（2026-12-20，D-070） | 项目自有 |


### 1.7 D-072 第四幕收束（4-06～4-08）、七结局卡、BGM-C 与结局语音（NA-179 ～ NA-197；全 AI / 程序化 · demo 临时资产 · 后续打磨逐步替换）

> **口径（D-060 / D-072）**：用户确认 demo 完全使用 AI 素材与 AI 制作，不设人工画师 / 配音 / 混音，后续打磨逐步替换。本节新增运行期素材均为 2026-12-20 由主 Agent 在本机生成 / 处理：BG-11 秋日水尺静帧 `image_gen`（seedream_5.5），微动循环为静帧经 `ffmpeg zoompan` 程序化生成（**非生成式视频**）；BGM-C 双分层为纯标准库程序化合成（**非生成式模型、非采样、无低频脉冲 / 心跳**；原 `text_to_music` 请求曾被版权相似性检查拦截，未重试），经 `audio_pipeline.py` 循环 / 响度 / 真峰值处理；3 条结局语音为 `text_to_audio_plus` 合成（虚构合成音色，不克隆真人）。
> **结局卡（D-072）**：`reading_flow.rpy` 新增 `LW_ENDING_CARDS` 与 `lw_ending_card` 屏；只显示「结局」+ 标题 + 一句台词 + 「继续」，不出现 Good / Bad / True、分数、完成度、百分比；7 个结局不是好 / 坏评分。4-08 结束后试读结束屏提供「求助资源」按钮。
> **画面 / 音频接入**：`scene_visuals.rpy`（NA-99）新增 `bg_dike_autumn`（`Movie` 微动循环）与 `a4_06` / `a4_07` / `a4_08` 映射（4-07 按结局切 `bg_room_night` / `bg_alley_night` + 许野 / `bg_tailor_workbench` 或 `bg_tailor_closed` + 林秀兰 / E-0 回 `bg_dike_autumn`）；`audio_layers.rpy`（NA-160）新增 BGM-C 双分层文件与 `bgm_night_low` 双通道（`bgm_l1` + `bgm_l2`，`maintenance>=4` 仅 L2 缓降 3dB）、4-06～4-08 场景映射、4-07 按 label 环境映射、3 条语音原文 cue。`screens.rpy`（NA-177）+ `accessibility.rpy`（NA-161）新增 PB-10 快捷栏「静音 / 取消静音」（切换全部混音器静音，不改音量条数值与草稿开关）。
> **资产原档**：`~/LowWaterAssets/art_src/asset-pack-v3/`（BG-11 原图 / 微动源）、`~/LowWaterAssets/audio_src/asset-pack-v3/`（BGM-C 分层 WAV、3 条语音 WAV），不进 Git 主库。

| ID | 类型 | 路径 | 大小（bytes） | SHA-256 | 来源 / 作者 | 授权 |
|---|---|---|---|---|---|---|
| NA-179 | ink 叙事脚本（4-06 泥线；D-072：第四幕 · [S] 呼吸口 / 母题收束；2,802 汉字 / 5 knots / 9 choices；只读不改任何轴与 ending_*；按 maintenance / place / flag_e0_happened + e0_tail / main_line + 入口旗标 / flag_cwc02_played / note_self 变体；3 组手记 + 2 处微选项 + 1 次 3 项零变量回应） | `01_narrative/ink/act4/4-06-mudline.ink` | 13,656 | `3921dc10c2a85e0dc5a47d47580c5db8e5c32f0d443b56dd17c5342135645b5a` | 本项目原创（主 Agent，2026-12-20，D-072） | 项目自有 |
| NA-180 | ink 编译产物（JSON，4-06 泥线） | `01_narrative/ink/act4/4-06-mudline.json` | 16,264 | `7c3349a3a0883831a87fc2d25c6cf0a87e81c682aed7e2d32017044e45fb71fb` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-181 | 生成物：Ren'Py 脚本（4-06 泥线，勿手改；5 knots） | `04_engine/renpy/low-water/game/ink_generated/a4_06.rpy` | 12,435 | `fd1a6f7db168d397d74b5033f422095bebead0c18be59c5d17dfeac03847bd9a` | `04_engine/tools/ink_build.mjs` 由 4-06 ink 生成 | 派生自 4-06 ink |
| NA-182 | 生成物：4-06 编译元数据（knots / cw / sha256） | `04_engine/renpy/low-water/game/ink_generated/a4_06.meta.json` | 354 | `17333f1916e372622fa8abefa3545dd7730175d543b4fb3be5fad735807fbcfc` | `04_engine/tools/ink_build.mjs` 生成 | 派生自 4-06 ink |
| NA-183 | ink 叙事脚本（4-07 后来的事；D-072：第四幕 · 七结局结算；5,571 汉字 / 12 knots / 32 choices；只读路由写 ending_id / ending_tail（E-0 三尾版 / E-A1/A2 / E-B1/B2 / E-C1/C2）；每结局 3 组手记 + 2–3 处微选项；不改任何轴；结局无好坏评分） | `01_narrative/ink/act4/4-07-later.ink` | 27,721 | `2b05478ba79dc6ca5fd77ad991ce31053682a47ba26e617532cc27e1336fbe92` | 本项目原创（主 Agent，2026-12-20，D-072） | 项目自有 |
| NA-184 | ink 编译产物（JSON，4-07 后来的事） | `01_narrative/ink/act4/4-07-later.json` | 31,973 | `457b8ca303d33ad5b213f1bdc770910682198c47cea00dc29dada68edf5c7e71` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-185 | 生成物：Ren'Py 脚本（4-07 后来的事，勿手改；12 knots，七结局路由） | `04_engine/renpy/low-water/game/ink_generated/a4_07.rpy` | 25,659 | `db2711c207ffd8e638e9a485f5f2cca8e1c9c1e6c867ec1395c84bf651ebd859` | `04_engine/tools/ink_build.mjs` 由 4-07 ink 生成 | 派生自 4-07 ink |
| NA-186 | 生成物：4-07 编译元数据（knots / cw / sha256） | `04_engine/renpy/low-water/game/ink_generated/a4_07.meta.json` | 429 | `edc9adc196d00df91215afa495ac9a8e129218a1a96f0dd023eb7bf874b4a74b` | `04_engine/tools/ink_build.mjs` 生成 | 派生自 4-07 ink |
| NA-187 | ink 叙事脚本（4-08 水位；D-074：第四幕 · 片尾 / 幕后字幕 / 求助资源入口；1,337 汉字 / 3 knots / 2 choices；按 7 结局 + E-0 三尾 A/B/C 各自专属收束回响 + note_self 三态；只读不改轴；顾问审读标注未启动） | `01_narrative/ink/act4/4-08-waterline.ink` | 7,425 | `c5af4a4dcb4a3526d71b1b22802806a3eff5fa0cc0a870fdde945f896080e9f0` | 本项目原创（主 Agent，2026-12-20，D-072） | 项目自有 |
| NA-188 | ink 编译产物（JSON，4-08 水位，D-074 补写后） | `01_narrative/ink/act4/4-08-waterline.json` | 8,610 | `6ca8ec89a8d137abe1ebb6f0d0d8e42d49b49428a86f44b81c9a3964c7341fbe` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-189 | 生成物：Ren'Py 脚本（4-08 水位，D-074 补写后，勿手改；3 knots） | `04_engine/renpy/low-water/game/ink_generated/a4_08.rpy` | 6,380 | `45050f689f1353006d41a76438d68520b98f8416c10d48bd27d1890fbb08826a` | `04_engine/tools/ink_build.mjs` 由 4-08 ink 生成 | 派生自 4-08 ink |
| NA-190 | 生成物：4-08 编译元数据（knots / cw / sha256，D-074 补写后） | `04_engine/renpy/low-water/game/ink_generated/a4_08.meta.json` | 323 | `e0a0819d01c2cec9d1d52fe2cbb8b2dec0c7a06a6feda7e383af3513f3bb58bd` | `04_engine/tools/ink_build.mjs` 生成 | 派生自 4-08 ink |
| NA-191 | BG-11 安澜堤·秋日水尺与桂花（1920×1080 PNG；4-06 / 4-07 E-0 后 / 4-08；AI 生成 · demo 临时资产 · 后续打磨逐步替换） | `04_engine/renpy/low-water/game/images/bg/bg_11_dike_autumn.png` | 3,181,593 | `9c94a811f22bb9e53bc3d0a6445222838a0619101944c79b4e8811e642fae8c3` | `image_gen`（seedream_5.5，2026-12-20；原图 2047×1152 归档 `~/LowWaterAssets/art_src/asset-pack-v3/bg_11_dike_autumn_raw.png`；参考 URL https://aka.doubaocdn.com/s/lwo86GR8DN） | AI 生成 · 临时运行期资产 |
| NA-192 | BG-11 安澜堤秋日微动循环（5.0 s / 1280×720 / 24 fps / VP9 静音；AI 生成 · demo 临时资产 · 后续打磨逐步替换） | `04_engine/renpy/low-water/game/video/bg11_dike_autumn_loop.webm` | 193,199 | `562d43cc99ec89e4422cc3e8cb9f8f90f49fdd9fbecad78f821b7803c7146963` | `ffmpeg` 对 NA-191 静帧做程序化微推拉（非生成式视频）；原档归档 `~/LowWaterAssets/art_src/asset-pack-v3/` | AI 生成派生 · 临时运行期资产 |
| NA-193 | BGM-C《低水位夜》L1 基础环境层（59.4 s 循环 / −23.9 LUFS / TP −14.1 dBFS / 44.1 kHz 立体声 MP3；4-06～4-08 bgm_l1 通道）；程序化合成（纯标准库，非生成式模型 / 非采样）· demo 临时资产 · 后续打磨逐步替换，可 SET-21 关闭 | `04_engine/renpy/low-water/game/audio/drafts/bgm_night_low_l1_draft.mp3` | 1,085,547 | `546879cdc8eeedad88895029a85cce11e21969f6545aeae08f3f84480ba19e50` | `/tmp/lw_gen_bgm_c.py` 纯标准库合成 60 s WAV（原档 `~/LowWaterAssets/audio_src/asset-pack-v3/bgm_night_low_l1_src.wav`）→ `audio_pipeline.py process --kind bgm --min-duration 59`（2026-12-20） | 项目自有程序化合成 · 临时运行期占位，非最终配乐 |
| NA-194 | BGM-C《低水位夜》L2 极简旋律层（59.4 s 循环 / −25.0 LUFS / TP −16.6 dBFS / 44.1 kHz 立体声 MP3；4-06～4-08 bgm_l2 通道，maintenance≥4 时缓降 3dB）；程序化合成（纯标准库，非生成式模型 / 非采样）· demo 临时资产 · 后续打磨逐步替换，可 SET-21 关闭 | `04_engine/renpy/low-water/game/audio/drafts/bgm_night_low_l2_draft.mp3` | 288,051 | `29cab6a9c0c01926462d07fa5c5d9dc3006ce6f587fedfed113bc630ca4c75f8` | `/tmp/lw_gen_bgm_c.py` 纯标准库合成 60 s WAV（原档 `~/LowWaterAssets/audio_src/asset-pack-v3/bgm_night_low_l2_src.wav`）→ `audio_pipeline.py process --kind bgm --min-duration 59`（2026-12-20） | 项目自有程序化合成 · 临时运行期占位，非最终配乐 |
| NA-195 | 沈青语音草稿（4-07 E-A1 / E-0 A）：「我买了菜。你要是今天不想让我进去，我把菜放门口就走。」（6.48 s）；AI 合成虚构音色，不克隆真人 · demo 临时资产 · 后续打磨逐步替换，可 SET-22 关闭 | `04_engine/renpy/low-water/game/audio/voice/v_shen_a407_door.mp3` | 78,725 | `e22b55988e3a1bc03bedacf9b87a360b4564217e332b510c4a2c91c9a6c37946` | `text_to_audio_plus`（2026-12-20；原档 WAV 归档 `~/LowWaterAssets/audio_src/asset-pack-v3/v_shen_a407_door.wav`；loudnorm I=-16:TP=-1.5:LRA=11，44.1 kHz 单声道 96k MP3；参考 URL https://aka.doubaocdn.com/s/aznEsLMBmF） | AI 生成 · 临时运行期资产；虚构角色 |
| NA-196 | 许野语音草稿（4-07 E-B1 / E-0 B）：「那就第二天再发。我又不催你。」（3.8 s）；AI 合成虚构音色，不克隆真人 · demo 临时资产 · 后续打磨逐步替换，可 SET-22 关闭 | `04_engine/renpy/low-water/game/audio/voice/v_xu_a407_nextday.mp3` | 46,438 | `1e442d26979064d6f809e9a089e095283696267d73cc3621bef01ba7a70ddf21` | `text_to_audio_plus`（2026-12-20；原档 WAV 归档 `~/LowWaterAssets/audio_src/asset-pack-v3/v_xu_a407_nextday.wav`；loudnorm I=-16:TP=-1.5:LRA=11，44.1 kHz 单声道 96k MP3；参考 URL https://aka.doubaocdn.com/s/BZuEFmmBDv） | AI 生成 · 临时运行期资产；虚构角色 |
| NA-197 | 林秀兰语音草稿（4-07 E-C1）：「这筐大的分得不对。」（2.308 s）；AI 合成虚构音色，不克隆真人 · demo 临时资产 · 后续打磨逐步替换，可 SET-22 关闭 | `04_engine/renpy/low-water/game/audio/voice/v_lin_a407_buttons.mp3` | 28,570 | `e31fb8ffd18d300aa6afc16ca854bd1cb5b5b6d09b68829cf339a19f8d5ae81f` | `text_to_audio_plus`（2026-12-20；原档 WAV 归档 `~/LowWaterAssets/audio_src/asset-pack-v3/v_lin_a407_buttons.wav`；loudnorm I=-16:TP=-1.5:LRA=11，44.1 kHz 单声道 96k MP3；参考 URL https://aka.doubaocdn.com/s/dIofQ2vOEZ） | AI 生成 · 临时运行期资产；虚构角色 |


### 1.8 D-074 内部打磨（NA-198；无新增美术 / 音频 / 视频资产）

> **口径（D-073 / D-074）**：本轮只做内部 demo 打磨——UI/UX 与阅读体验、内部测试补强、4-08 收束补写；不送审、不发布试玩、不回收试玩反馈、未开始替换 AI 素材。既有 AI / 程序化素材的「demo 临时资产 · 后续打磨逐步替换」标注不变；本轮未新增任何美术、音频或视频资产。
> **变更文件**：`screens.rpy`（NA-177）、`gui.rpy`（NA-178）、`accessibility.rpy`（NA-161）、`reading_flow.rpy`（NA-162）、`testcases.rpy`（NA-163）、`4-08-waterline.ink`（NA-187）/ `.json`（NA-188）/ `a4_08.rpy`（NA-189）/ `a4_08.meta.json`（NA-190）及 `sources.json`（NA-10）已按实际大小与 SHA-256 更新；新增 NA-198（走查工具，不进入游戏包）。
> **文档**：`01_narrative/endings.md`（v0.3）、`four-act-outline.md`（v0.6）、`branch-map.md`（v0.6）、`ink/act4/README.md`（v1.6）、`00_docs/engine-spec.md`（v0.14）、`accessibility-spec.md`（v0.8）、`decision-log.md`（D-074）、`07_playtest/bug-log.md`（v0.2，BUG-002）。

| ID | 类型 | 路径 | 大小（bytes） | SHA-256 | 来源 / 作者 | 授权 |
|---|---|---|---|---|---|---|
| NA-198 | 常驻走查工具（4-08《水位》结局变体：9 收束变体 × 4 种 `note_self` × 2 路径 = 72 路径；校验只读、无回句泄漏、无禁用词、片尾与落点句必现） | `04_engine/tools/test_finale_variants.mjs` | 5,607 | `d7ac88c0247824f896ad0c2e5e95a6cca024dd994570249841f51b3007264b51` | 主 Agent（2026-12-20，D-074；inkjs + Node v22.23.2） | 项目自有 |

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

> 注（D-071）：运行期另有 **BG-10 堤下街口公交站·傍晚小雨** 的 demo 临时版 `game/images/bg/bg_10_bus_stop_rain.png`（NA-170，AI 生成）与微动循环（NA-171）；与计划表中的 `bg_10_sister_door` 编号重名，后续正式稿编号另行整理。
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

> 注（D-072）：运行期已有 **BGM-C《低水位夜》** demo 临时双分层 `bgm_night_low_l1_draft.mp3` / `bgm_night_low_l2_draft.mp3`（NA-193 / NA-194，程序化合成，非生成式模型 / 非采样）；BGM-A/B 为既有草稿（NA-145 / NA-146）。正式三层版仍待产出。
| AMB-01 ~ AMB-07（7 条） | 环境循环 | `03_audio/final/amb_*_loop.ogg` | 未产出 | 待定（自录/开源采样需记录授权） |
| SFX-01 ~ SFX-24（24 条） | 日常动作 / 界面 | `03_audio/final/sfx_*.ogg` | 未产出 | 待定 |
| 语音 | 游戏内语音草稿（demo 临时，AI 合成虚构音色，13 条） | `04_engine/renpy/low-water/game/audio/voice/*.mp3` | **已产出 13 条运行期草稿（NA-153～NA-159 见 §1.5；NA-172～NA-174 见 §1.6；NA-195～NA-197 见 §1.7）**；正式版语音方案待定 | AI 生成 · demo 临时资产 · 可 SET-22 关闭 |

### 2.6 情绪板（`02_art/moodboard/`，非最终资产）

| ID | 说明 | 状态 | 规则 |
|---|---|---|---|
| MB-01 ~ | 情绪板 / 构图草图 / 色彩探索 | **已产出 10 张 AI 草稿（NA-71～NA-80，见 §1.2）；非最终资产，需人工重绘** | 若使用 AI 生成：文件名前缀 `ai-draft_`，本表登记“AI 辅助 / 不得作为最终资产”与生成工具、日期；不得用于真实人物肖像或受版权保护风格 |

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
| v0.3 | 2026-12-19 | Phase 7.2 交互接入（D-038）：新增 NA-11～NA-49（13 个正式场景的 ink/JSON/生成 rpy，共 39 行）；NA-09/NA-10 随 ink_build 更新；截图基线 36 张 |
| v0.4 | 2026-12-19 | Phase 7.2 第二幕收尾（D-039）：新增 NA-50～NA-58（2-07/2-08/2-09 的 ink/JSON/生成 rpy）；1-06、2-01/02/04/05 补变量上限 clamp 并同步 hash；NA-09/NA-10 更新；试读流程接入 2-07～2-09（CW-07 提示卡） |
| v0.5 | 2026-12-19 | Phase 7.2 第三幕开篇（D-040）：新增 NA-59～NA-64（3-01 涨水、3-02 占线 的 ink/JSON/生成 rpy）；NA-09/NA-10 随 ink_build 更新；试读流程接入第三幕 3-01～3-02（共 18 场景）；截图基线 44 张 |
| v0.6 | 2026-12-19 | Phase 7.2 第三幕 3-03《四天》（D-041）：新增 NA-65～NA-67（3-03 四天 的 ink / JSON / 生成 rpy）；NA-09/NA-10 随 ink_build 更新（NA-10 sources.json 变更为 15,837 字节）；试读流程接入第三幕 3-01～3-03（共 19 场景）；截图基线 48 张 |
| v0.7 | 2026-12-19 | D-042 真实展现校准：3-03《四天》写实修订（3,120→4,239 汉字；结构 / 变量 / 门槛 / 结算未动）；NA-65 / NA-66 / NA-67 / NA-10 随重编译更新；48 张截图基线重生成；`verify_assets.py` 通过 |
| v0.8 | 2026-12-19 | D-043 写实回修第一批：第一幕 7 场 + 第二幕 9 场正文补写实（身体体感 / 医疗流程重量 / 粗糙口语），16 个 ink 合计 27,702 汉字（+2,104；全库 38,413）；结构 / 变量 / 门槛 / 结算 / CW 未动；NA-10 与 act1/act2 对应 NA 行随重编译更新；48 张截图基线重生成；`verify_assets.py` 通过 |
| v0.9 | 2026-12-19 | D-044 写实回修第二批 + 第三幕 3-04《关着的门》（C-转折）：3-01 3,287→3,772、3-02 2,972→3,481 汉字（仅正文）；新增 3-04 ink 3,394 汉字及 NA-68/69/70；全库 22 个 ink 合计 42,801 汉字；试读流程 20 场景；截图基线 52 张（全量 23 用例 / 53 断言）；Phase A 情绪板 AI 草稿 NA-71～NA-80 合入（非最终资产）；`verify_assets.py` 通过 |
| v0.10 | 2026-12-19 | D-046 跨媒介素材路线 v1.0 + 首批 AI 草稿：NA-81 视频微动（5.06 s / 720p / HEVC，705,096 B）、NA-82 BGM 草稿（60 s m4a，1,457,965 B）、NA-83 雨天环境草稿（15.2 s WAV，2,685,528 B）；全部标“AI 辅助草稿 · 不得作为最终资产”；`.gitattributes` 覆盖 m4a / aac；`verify_assets.py` 通过 87 项 |
| v0.11 | 2026-12-19 | D-048 D-045 试点：3-04「此刻手记」词条 + 玩家自述 + 5 处微选项（3,979 汉字）；全库 43,410 汉字；新增 NA-84（`systems/note_card.rpy`）；NA-68/69/70、NA-09/NA-10 与 20 个场景 JSON 更新（`globals.ink` 增 6 变量 → 24 变量）；24 用例 / 56 断言 / 57 截图基线；`verify_assets.py` 通过 88 项 |
| v0.12 | 2026-12-19 | D-051 3-05《巡堤》落地（3,673 汉字；主选项硬编码收缩旁路 + 6 处微选项 + 手记 3 组 + note_self 四选一；128 路径 / 2 终态）——新增 NA-85 / NA-86 / NA-87；NA-10 更新（17,405 B）；`ink_vars.rpy` 不变（24 变量）；26 用例 / 59 断言 / 61 截图基线；试读 21 场景至 3-05；`verify_assets.py` 通过 |
| v0.13 | 2026-12-19 | D-053 3-06《水退了》[S] 呼吸口落地（3,086 汉字、8 knots、64 路径 / 1 终态；无主选项 / 无结算、6 处微选项零变量、手记 3 组 + `note_self` 四选一；3,086 汉字；全库 50,169 汉字 / 24 文件）——新增 NA-88 / NA-89 / NA-90；NA-10 更新（18,124 B）；`ink_vars.rpy` 不变（24 变量）；27 用例 / 60 断言 / 64 截图基线；试读 22 场景至 3-06；`verify_assets.py` 通过 |
| v0.14 | 2026-12-19 | D-054 3-07《空白的表》（A-3）落地（3,687 汉字、14 knots、192 路径 / 3 终态；6 处微选项零变量、手记 3 组 + `note_self` 四选一；全库 53,855 汉字 / 25 文件）——新增 NA-91 / NA-92 / NA-93；NA-10 更新（18,981 B）、NA-88～NA-90 更新（3-06 `note_1` 修正后重编译）；D-055 新增 NA-94 / NA-95（AI 草稿 MP3 运行期占位，可 SET-21 关闭）；`ink_vars.rpy` 不变（24 变量）；31 用例 / 61 断言 / 69 截图基线；试读 23 场景至 3-07；`verify_assets.py` 99 项通过 |
| v0.15 | 2026-12-19 | D-056 Phase B 美术 AI 辅助稿作为临时首版运行期美术接入：新增 NA-96 / NA-97 / NA-98（`game/images/` 3 PNG）与 NA-99（`systems/scene_visuals.rpy`）；新增 §1.4 登记交付包 NA-100～NA-107（清洁版 4 + 标注预览 4，清洁版与运行期逐字节一致）；§1.3 增补运行期美术说明；D-057 音频草稿默认保留（NA-94 / NA-95 不变，SET-21 默认开）；D-058 确认 3-07 ③ `accuracy_A−1` 保留、3-06 `note_1` 修正；全量 32 用例 / 61 断言 / 72 截图基线；试读 23 场景（2-02 / 2-06 带 BG-08a、3-07 带沈青立绘）；NA-99 与新增资产 `verify_assets.py` 校验通过 |
| v0.16 | 2026-12-19 | D-059 第三幕 3-08《坐在堤上的人》（CW-02，默认跳过并显示摘要）落地：新增 NA-108（ink，1,605 汉字 / 2 knots / 1 路径 1 终态 / 零变量改动）、NA-109（JSON）、NA-110（`a3_08.rpy`）；NA-10 `sources.json` 更新（19,723 B）；`reading_flow.rpy` 接入 `# cw-skip` 模板 B（默认跳过 → 摘要 → 与播放路径零变量差异），试读 24 场景（至 3-08）；全量 34 用例 / 63 断言 / 76 截图（新增 t32 默认跳过 `72`～`73`、t33 允许播放 `74`～`75`）；`verify_assets` 114 项通过；发行包 v1.13 |
| v0.17 | 2026-12-19 | D-060 / D-061 / D-062：全 AI 制作口径与音频替换调研；3-09《最低的一格》落地（NA-111～NA-113），`globals.ink` 新增 `w1_pick` / `main_line`（26 变量），2-09 记录 `w1_pick`（相关行更新），全库 JSON 重编译（25 个 JSON hash 更新）；`ink_vars.rpy` 861 B、`sources.json` 20,514 B 更新；试读 25 场景；全量 36 用例；资产校验项随新增行 +3 |
| v0.18 | 2026-12-20 | D-063 音频 R1：新增 NA-117（`audio_pipeline.py`）/ NA-118（`r1_report.json`）；NA-94（1,127,817 B `00877c7b…`）/ NA-95（2,428,262 B `8a7cd586…`）经 R1 重写（无缝 + 真峰值 −3.4 / −3.1 dBFS）；D-064 第四幕 4-01《木牌》落地：新增 NA-114（ink 19,918 B）/ NA-115（JSON 21,515 B）/ NA-116（`a4_01.rpy` 17,846 B）；NA-10 `sources.json` 更新（21,296 B）；D-065 设置页 AI 标注改 D-060 新口径（SET-21「音频草稿（AI 生成 · 临时资产）」）；试读 26 场景（至 4-01）；全量 37 用例 / 79 截图基线；校验项 117 → 122 |
| v0.19 | 2026-12-20 | D-066 全素材二次接入：NA-99 `scene_visuals.rpy` 扩用（BG-08a → 1-05 / 2-09 `w_c` / 4-01 `inside`；沈青立绘 → 1-06 / 2-05 / 2-08 / 2-09 `w_a`；视频 `Movie` 背景 → 3-01 `levee_morning`）；新增 NA-119（WebM/VP9 577,803 B `4a10d38c…`，派生自 NA-81）；`audio_layers.rpy` 增 3-01 `rain_and_umbrella` 起雨回调（NA-95 扩用）；38 用例 t37 / 83 截图基线；校验项 122 → 123 |
| v0.20 | 2026-12-20 | D-067 第四幕 4-02《十点前》落地：新增 NA-120（ink 22,252 B）/ NA-121（JSON 24,027 B）/ NA-122（`a4_02.rpy` 20,135 B）；NA-10 `sources.json` 更新（22,145 B）；试读 27 场景（至 4-02、第四幕章卡「4-01 ～ 4-02（试读）」）；4-02 保持 `bg paper` 无立绘（7 号楼门口 / 巷口炒粉摊暂无对应临时背景）；`reading_flow.rpy` 接入 `a4_02`；新增 t38（B 线 ① → `place` 1→2，截图 `83`）/ t39（A 线简略背景，截图 `84`）；全量 40 用例 / 85 截图；`verify_assets` 126 项通过；发行包 v1.16 |
| v0.21 | 2026-12-20 | D-068 第四幕 4-03《一床被单》落地：新增 NA-123（ink 27,248 B）/ NA-124（JSON 27,761 B）/ NA-125（`a4_03.rpy` 23,827 B）；NA-10 `sources.json` 更新（22,967 B）；NA-99 `scene_visuals.rpy` 扩用（7,188 B，沈青立绘 → 4-03）；试读 28 场景（至 4-03、第四幕章卡「4-01 ～ 4-03（试读）」）；CW-04 三档；新增 t40（A 线 ① `exposure_A` 1→2，截图 `85`）/ t41（B 线简略背景 + n_door 沈青 worried 立绘，截图 `86`）；全量 42 用例 / 87 截图；`verify_assets` 129 项通过；发行包 v1.17 |
| v0.22 | 2026-12-20 | D-069 第四幕 4-04《工作台》+ AI 素材扩充包：新增 NA-126～NA-129（4-04 ink 22,272 B / JSON 24,266 B / `a4_04.rpy` 19,148 B / meta 437 B）、NA-130～NA-137（8 张 AI 背景）、NA-138～NA-139（林秀兰 / 许野透明立绘）、NA-140～NA-145（6 段静帧微动 WebM）、NA-146～NA-152（BGM-B + 4 环境 + 2 SFX）、NA-153～NA-159（7 条 AI 语音）、NA-160～NA-165（audio_layers / accessibility / reading_flow / testcases / ink_build / ink_paths）；NA-09 `ink_vars.rpy` 895 B、NA-10 `sources.json` 23,754 B、NA-99 `scene_visuals.rpy` 11,352 B 及 30 个 ink JSON 随 `flag_c3_took` 重编译更新；试读 29 场景；全量 46 用例 / 91 截图基线；`verify_assets` 校验 165 项；BGM-C 被版权相似性检查拦截未重试 |
| v0.23 | 2026-12-20 | D-070 / D-071：UI/UX 纸面主题优化（主菜单 / 标准游戏菜单 / 确认框 / 选项 / 对话窗 / 快捷栏）；第四幕 4-05《接住 / 没有发生》落地（新增 NA-166～NA-169：ink 40,350 B / JSON 48,203 B / `a4_05.rpy` 36,960 B / meta 534 B）；新增 NA-170～NA-171（BG-10 公交站静帧 + 5 s 微动 WebM）、NA-172～NA-174（3 条核心台词语音）、NA-175（雨伞 SFX）、NA-176～NA-178（`ui_styles.rpy` / `screens.rpy` / `gui.rpy`）；`globals.ink` 增 4 个变量（27 → 31），全库 32 个 ink JSON 与 `ink_vars.rpy` / `sources.json` 更新；试读 30 场景；全量 52 用例 / verify_assets / 发行包 v1.19 |
| v0.24 | 2026-12-20 | D-072：第四幕 4-06《泥线》/ 4-07《后来的事》（七结局）/ 4-08《水位》落地（新增 NA-179～NA-190：3 个 ink + JSON + `a4_06/07/08.rpy` + meta）；新增 NA-191～NA-192（BG-11 秋日水尺静帧 + 5 s 微动 WebM）、NA-193～NA-194（BGM-C 程序化双分层 L1/L2）、NA-195～NA-197（3 条结局语音）；`globals.ink` 增 2 个变量（31 → 33），全库 35 个 ink JSON 与 `ink_vars.rpy` / `sources.json` 更新；`scene_visuals.rpy` / `audio_layers.rpy` / `reading_flow.rpy` / `screens.rpy` / `accessibility.rpy` / `testcases.rpy` 更新（33 场景 / 结局卡 / 求助资源按钮 / PB-10 一键静音 / t52～t62）；全量 63 用例 / 资产校验 / 发行包 v1.20 |
| v0.25 | 2026-12-20 | D-074 内部打磨：4-08《水位》补写 7 结局 + E-0 三尾收束回响（858 → 1,337 汉字；全库 94,840；第四幕 35,773）；E-0 结局卡三尾台词 + 「继续」加宽；快捷栏双组分隔 / 统一 19 px / 触屏中文化并补静音；历史屏自适应高度 + 跟随阅读字号 / 字体 / 行距；t60 强化 + t63（全量 64 用例 / 截图基线 125 张）；新增 NA-198（`test_finale_variants.mjs`，72 路径通过）；NA-10 / NA-161 / NA-162 / NA-163 / NA-177 / NA-178 / NA-187～NA-190 更新；`verify_assets.py` 通过 202 项；发行包 v1.21；未送审 / 未发布试玩 / 未替换 AI 素材 |
