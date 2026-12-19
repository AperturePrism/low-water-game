# 《低水位》资产清单（Asset Manifest）

| 字段 | 内容 |
|---|---|
| 版本 | v0.21（**D-068 第四幕 4-03《一床被单》落地**：`main_line == "A"` 完整展开（3 主选项：①「（把门打开。）姐，进来坐会儿吧。不过今天别收我屋子。」→ `exposure_A+1`（clamp 3）、②「（把门打开。）……也还好。」→ 无变化、③「（手放在门把上，没有拧。）……我没事。被单你放门口吧。」→ `maintenance+1`（clamp 5）；6 微选项 + 手记 3 组 + `note_self` + `accuracy_A>=2` 变体；`maintenance>=4` 变体）；其他主线（B / C / 空）为简略背景场景（无主选项、零变量、3 微选项 + 手记 3 组）；沈青立绘 worried / warm 扩用至 4-03（D-068）；新增 NA-123～NA-125（4-03 ink / JSON / `a4_03.rpy`）；`sources.json`（NA-10）与 `scene_visuals.rpy`（NA-99）更新；CW-04 三档；试读 28 场景（至 4-03）；全量 42 用例 / 87 截图基线 / 资产校验 129 项；发行包 v1.17。v0.20 及之前增补保留） |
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
| NA-09 | 生成物：ink 变量默认值（ink_vars.rpy） | `04_engine/renpy/low-water/game/ink_generated/ink_vars.rpy` | 861 | `b64c9ea57bf8f637cdc050e57c3a267666a211b5a60e659b035abd1e4672c9b9` | `04_engine/tools/ink_build.mjs` 生成 | 派生自 NA-01 / NA-05 |
| NA-10 | 生成物：ink 源文件校验清单（sources.json） | `04_engine/renpy/low-water/game/ink_generated/sources.json` | 22,967 | `ec6bdf8f324f5c89258ec26039daca67588e66988518b0ca3791fcdac407f3ad` | `04_engine/tools/ink_build.mjs` 生成 | — |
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
| NA-24 | ink 编译产物（JSON，1-01 水位标尺） | `01_narrative/ink/act1/1-01-water-gauge.json` | 7,687 | `8fd1c4489743866c66c2efd84885c08954cd7f444ba2bc476a5f8a11e7e8fc56` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-25 | ink 编译产物（JSON，1-02 索书号） | `01_narrative/ink/act1/1-02-call-number.json` | 8,252 | `fbd1d3f645a0501f3f9864438d9082275a1d593526f39dc1a0d42afa25930930` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-26 | ink 编译产物（JSON，1-04 巷口） | `01_narrative/ink/act1/1-04-alley-mouth.json` | 7,291 | `f1efefe8966f96ac8ca2ca1d7d659f476200f24cf74ac9ec215193c5093885cb` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-27 | ink 编译产物（JSON，1-05 下周三） | `01_narrative/ink/act1/1-05-next-wednesday.json` | 7,380 | `d47a8f0e3b219c414c73b9fe25efa115038a9c0c6f946af794f56fcbf648012e` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-28 | ink 编译产物（JSON，1-06 周日的饭（A-1）） | `01_narrative/ink/act1/1-06-sunday-dinner.json` | 13,078 | `864a9692a4efb8e194f1bf501ce330ed9084e78877aa81c6b0bdb90aed12277e` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-29 | ink 编译产物（JSON，1-07 退水的滩涂） | `01_narrative/ink/act1/1-07-exposed-mudflat.json` | 6,278 | `b059d8605da759ed80bd29f018443448efebe78e16c271abf2387ae4676c3c45` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-30 | ink 编译产物（JSON，1-08 第一格） | `01_narrative/ink/act1/1-08-first-notch.json` | 5,126 | `cd2ece5ae155e5259be1ceb6d277a59bff92046503474a29a442d90f7bc34f2e` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-31 | ink 编译产物（JSON，2-01 表） | `01_narrative/ink/act2/2-01-the-table.json` | 7,805 | `3a54481bf9f9890551e0cf68da65f222dbf2c97dba59641d7777a09eee7c71db` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-32 | ink 编译产物（JSON，2-02 改裤脚（C-1）） | `01_narrative/ink/act2/2-02-hem.json` | 8,417 | `449ce7b292fb946fd5b238ede700ccf46f02f111d89e4d8a5bee6edc26f5ec5a` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-33 | ink 编译产物（JSON，2-03 梅雨） | `01_narrative/ink/act2/2-03-plum-rain.json` | 7,165 | `762979a8970e6eddb40475069463810968eb59143cf74eab8f4b5148a15e47ef` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-34 | ink 编译产物（JSON，2-04 外号（B-1）） | `01_narrative/ink/act2/2-04-nickname.json` | 9,283 | `60f60a603230f38e74aa612338bb4489ad25bee115a7d78774af47f0f16d199e` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-35 | ink 编译产物（JSON，2-05 家宴（A-2）） | `01_narrative/ink/act2/2-05-family-feast.json` | 13,766 | `f0883b966ebbf5e8decbae02a3ed9fae15f427992cf03b7a3dbb183e5ef81151` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-36 | ink 编译产物（JSON，2-06 灰线（C-2）） | `01_narrative/ink/act2/2-06-chalk-line.json` | 7,860 | `0a4488eb28276e444a0864f89706641fec34afadad2ef1c9b9d75f1567acec54` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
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
| NA-53 | ink 编译产物（JSON，2-07 两点十七分） | `01_narrative/ink/act2/2-07-two-seventeen.json` | 11,581 | `095ca5cf3bfc80ec0120d8b4218ccfdec287639109f20b20462846ba85b5044d` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-54 | ink 编译产物（JSON，2-08 提前的勾／表上的空格（A-转折）） | `01_narrative/ink/act2/2-08-early-tick.json` | 17,238 | `b4707fbb8894b4db1c00b639e2b16a21a6b75ff447bfaea1c7cac0f3736268a5` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-55 | ink 编译产物（JSON，2-09 蝉（W-1 · 第二幕幕末）） | `01_narrative/ink/act2/2-09-cicada.json` | 11,452 | `96dda0d56aadddf3408a94d1549909bdb7a138c49fdde0f4c65acbd4e96383e8` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-56 | 生成物：Ren'Py 脚本（2-07 两点十七分，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_07.rpy` | 10,673 | `dfb9ea56dcd5f8b6300ec339992237805eb006ac188a18df8af86bcfb044d0b5` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-57 | 生成物：Ren'Py 脚本（2-08 提前的勾／表上的空格（A-转折），勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_08.rpy` | 13,971 | `4883c63fb90efedc52ede4909f29d8e51e4e997f06ff6690a4d700699b2698c1` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-58 | 生成物：Ren'Py 脚本（2-09 蝉（W-1 · 第二幕幕末），勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_09.rpy` | 9,905 | `616b4bbec0d37a635117c12716b6282bcd4fb62a0c4ea75ffc8a53daa3f0c664` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-59 | ink 叙事脚本（3-01 涨水） | `01_narrative/ink/act3/3-01-flood.ink` | 17,639 | `25663b44c0b328c7214bb1e390d7a479e96d4a2e6a9af6272b75189428b9a128` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-60 | ink 叙事脚本（3-02 占线（[G] 选项收缩极端演示）） | `01_narrative/ink/act3/3-02-busy.ink` | 18,290 | `714b751f4e4b7a0a898b0cef6c48cc99685ee5b8f4614431668ef4e6f8ddad0c` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-61 | ink 编译产物（JSON，3-01 涨水） | `01_narrative/ink/act3/3-01-flood.json` | 17,840 | `b645a89dd9bd52226d7d3b72c9131b9fb4f6e8065a98cfa5d78ed291196408a7` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-62 | ink 编译产物（JSON，3-02 占线） | `01_narrative/ink/act3/3-02-busy.json` | 19,371 | `c4f12d1d4ca51df3fdd7ad5312d2edb7b5d38019b3d46f7a3aae6ceee979a48f` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-63 | 生成物：Ren'Py 脚本（3-01 涨水，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a3_01.rpy` | 16,349 | `71000e3ef8b542899ff54f3513587eaa6c0a4c19ff6bd1d29d07d281235c3426` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-64 | 生成物：Ren'Py 脚本（3-02 占线，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a3_02.rpy` | 17,296 | `d9c6af377cbba4680ef59e26f1925e97176a3429b54ceb07686364d6695741b2` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-65 | ink 叙事脚本（3-03 四天（B-转折）；D-042 写实修订 4,239 汉字） | `01_narrative/ink/act3/3-03-four-days.ink` | 22,069 | `6583270bd544fb7fc9bd462450010dadf3f7c64e469b6ef6496af918bf564fef` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-66 | ink 编译产物（JSON，3-03 四天） | `01_narrative/ink/act3/3-03-four-days.json` | 21,661 | `f2669f1a9a2137a1e53e7f51c1305f40c3c1c37983ada991eb3c3389eaa280df` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-67 | 生成物：Ren'Py 脚本（3-03 四天，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a3_03.rpy` | 19,186 | `6984d1739a390470449b34995a19b6ef10e9dcbb0e8180f57536c31848ae1cee` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-68 | ink 叙事脚本（3-04 关着的门（C-转折）；D-044 新增 3,394 汉字；D-048 手记 + 5 处微选项 → 3,979 汉字） | `01_narrative/ink/act3/3-04-closed-door.ink` | 21,563 | `fd64d160d9ea02f09fa81a23a850093adc0754e86abdad40f640fde83f4305ad` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-69 | ink 编译产物（JSON，3-04 关着的门） | `01_narrative/ink/act3/3-04-closed-door.json` | 22,247 | `d3702d6439f61156c568801810274953e70da4a833ec8ee9cf2e239f9ec53456` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-70 | 生成物：Ren'Py 脚本（3-04 关着的门，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a3_04.rpy` | 18,461 | `d3ecd270512b7d556716cb8ff38ddd6af4ea508fc620e6b0992540e61f17f4f1` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-84 | 引擎系统脚本（D-045「此刻手记」：折角便签入口 / 1.6 秒自动翻开 / 完整便签与玩家自述，D-048） | `04_engine/renpy/low-water/game/systems/note_card.rpy` | 10,420 | `e2e44f07f64832087797c97f513019a67dfe923ebab335b9e3504952c8980d44` | 本项目原创（Phase 7.2，D-045 / D-048） | 项目自有 |
| NA-85 | ink 叙事脚本（3-05 巡堤（B-3）；D-051 新密度：硬编码收缩旁路 + 6 处微选项 + 此刻手记词条 + `note_self` 引用；3,673 汉字） | `01_narrative/ink/act3/3-05-patrol.ink` | 19,367 | `60b46ba3325b7d3cc5609fd53f37cb433e4b3fa4d598a97159fbdf047566c6df` | 本项目原创（Phase 7.2，D-051） | 项目自有 |
| NA-86 | ink 编译产物（JSON，3-05 巡堤） | `01_narrative/ink/act3/3-05-patrol.json` | 19,863 | `201b18d5efe4e846c0a672ea3094527a18dafd6065c5d6f24a131222615b8b48` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-87 | 生成物：Ren'Py 脚本（3-05 巡堤，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a3_05.rpy` | 16,452 | `d765d8ccdcb3036c6c95200562ea2b0c07c95d8ceee026dc08c34d68c4f8edc4` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-88 | ink 叙事脚本（3-06 水退了（[S] 呼吸口）；D-053 新密度：无主选项 / 无结算、6 处微选项零变量、手记 3 组 + `note_self` 四选一；D-054 连续性修正 note_1 →「明天中午去姐家」；3,085 汉字） | `01_narrative/ink/act3/3-06-receded.ink` | 14,568 | `45f917aa759765dd3eba2997bfec4ef1ad49de7d4739cbe265d72d6033eb5373` | 本项目原创（Phase 7.2，D-053 / D-054） | 项目自有 |
| NA-89 | ink 编译产物（JSON，3-06 水退了） | `01_narrative/ink/act3/3-06-receded.json` | 15,199 | `3fc4784a5223af9e98f47248b25cccc90bd3b95a5b14f01f16d41e3824bbeb8a` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-90 | 生成物：Ren'Py 脚本（3-06 水退了，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a3_06.rpy` | 12,819 | `142b2e4c3136ba491178f6e764f7c67d0ea6166d1baada454dae585544a4e9b6` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-91 | ink 叙事脚本（3-07 空白的表（A-3 分水岭）；D-054：主选项 3（含高准确度变体 ②）+ 6 处微选项零变量 + 手记 3 组 + `note_self` 四选一；① accuracy 判定 2/1/0；③ accuracy −1 例外；3,687 汉字 / 14 knots / 192 路径 3 终态） | `01_narrative/ink/act3/3-07-blank-table.ink` | 20,596 | `54782a761c930567bcc77ea17d75c1e2df2fd0d73e0b6ad98fcaa344fc86f815` | 本项目原创（Phase 7.2，D-054） | 项目自有 |
| NA-92 | ink 编译产物（JSON，3-07 空白的表） | `01_narrative/ink/act3/3-07-blank-table.json` | 21,768 | `299fccd66fd3b5fd7e9041fb95d1a5dd2aecaf797eaed3db47dbcfe99c92da33` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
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
| NA-99 | 运行期场景画面系统（`scene_visuals.rpy`：`lw_apply_scene_visual` / `lw_visual_on_label` / `label_callbacks` 注册 / `Movie` 视频背景；D-056 初版，D-066 扩用 BG-08a、沈青立绘与视频 NA-119，D-068 沈青立绘扩用 4-03《一床被单》：c_yes worried → c_yes_talk warm、c_deflect worried、c_closed 不显示、n_door worried、tail / n_back / scene_end 隐藏） | `04_engine/renpy/low-water/game/systems/scene_visuals.rpy` | 7,188 | `99e4e826896c11171db4bb843931be74099c2b2c608d5ffd76ba28d267c39638` | 主 Agent（D-056，2026-12-19；D-066 / D-068，2026-12-20） | 项目自有代码 |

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
| NA-109 | ink 编译产物（JSON，3-08 坐在堤上的人） | `01_narrative/ink/act3/3-08-person-on-dike.json` | 7,882 | `d71ac629441ff959f4f1f032c5e063debdcec586ded922153b2b701d8d1e2b55` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-110 | 生成物：Ren'Py 脚本（3-08 坐在堤上的人，勿手改；含 `# cw-skip` 原文段 / 摘要段） | `04_engine/renpy/low-water/game/ink_generated/a3_08.rpy` | 7,187 | `f6e1a14be2701df04762b6d63d87dd9f430af03127f3093fb8670bb5d1984d6f` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-111 | ink 叙事脚本（3-09 最低的一格；D-062：W-2《撑不住之后，你想到谁》4 主选项 + 6 处微选项 + 手记 + note_self；① 姐姐 weight_A+2 / ② 许野 weight_B+2 / ③ 林师傅 weight_C+2 / ④ 谁也没想到 均 +0；幕末按 argmax + 平局规则锁 `main_line`；3,460 汉字 / 12 knots / 256 路径 / 4 终态） | `01_narrative/ink/act3/3-09-lowest-notch.ink` | 19,472 | `c2ccc8a9a6b8466eead3576fc7166aa1110126e3b2a828d7726b13a80688cd39` | 本项目原创（Phase 7.2，主 Agent 写稿，待叙事顾问审读） | 项目自有 |
| NA-112 | ink 编译产物（JSON，3-09 最低的一格） | `01_narrative/ink/act3/3-09-lowest-notch.json` | 22,884 | `07e1fa94787dadfe1ae71767531c65501c9b600370e91d215ec84f6096cf5030` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-113 | 生成物：Ren'Py 脚本（3-09 最低的一格，勿手改；含 `main_line` 锁定与 4 变体） | `04_engine/renpy/low-water/game/ink_generated/a3_09.rpy` | 17,056 | `62e4d283449d4efe79204f83bc08212af3fcbf0b6089a05713518abc2096818d` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-114 | ink 叙事脚本（4-01 木牌；D-064：第四幕开篇；按 `main_line` A/B/C 在铺子门口切换来意变体；主选项 2 项：① 留下分扣子 → `place+1`（clamp 2），② 坐一会儿就走 → 无变化；6 处微选项零变量 + 手记 3 组 + `note_self` 四选一；仅 CW-01；4,044 汉字 / 11 knots / 128 路径 / 2 终态） | `01_narrative/ink/act4/4-01-wooden-sign.ink` | 19,918 | `02909484266108a8da0933dfb27e2e82561e2e0f0d859410a8d3df6027dd77aa` | 本项目原创（主 Agent 写稿，2026-12-20；待叙事顾问审读） | 项目自有 |
| NA-115 | ink 编译产物（JSON，4-01 木牌） | `01_narrative/ink/act4/4-01-wooden-sign.json` | 21,515 | `6ab58d842ab09ebf4de4b15727380b67715ad6716076728cdd9cc40cf909f6c0` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-116 | 生成物：Ren'Py 脚本（4-01 木牌，勿手改；含 `main_line` 来意变体与 `maintenance` / `place` 变体） | `04_engine/renpy/low-water/game/ink_generated/a4_01.rpy` | 17,846 | `6e2975d151c9d253b91758acb5be5522f24edde04d530693b828f55f5d7d1e25` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-117 | 音频自动处理管线（`measure` / `process` / `r1`：尾头交叉淡化无缝循环、平铺、两遍 loudnorm + 真峰值上限迭代、采样级接缝检查、报告；纯标准库 + ffmpeg/ffprobe；D-063） | `04_engine/tools/audio_pipeline.py` | 14,963 | `c57e12581d67cb4a6719a14ba074969abc00a2a832c2604053f09ce00380eb87` | 主 Agent（D-063，2026-12-20） | 项目自有代码 |
| NA-118 | 音频 R1 处理报告（NA-94 / NA-95 处理前 / 后实测、循环单位、母带尝试、sha256；D-063） | `03_audio/drafts/r1_report.json` | 3,586 | `9852b13d488d3d32ce05a2116a39db9ee6a60b688af2c5d5a8d5d9b0e4bf01b3` | `04_engine/tools/audio_pipeline.py r1` 生成（2026-12-20） | 派生自 NA-82 / NA-83 实测 |
| NA-119 | 视频草稿 · 运行期派生版（AI 生成 · 水位标尺涨水晨 5.06 s / 1280×720 / WebM VP9 静音循环；NA-81 去 AAC 音轨转码，接入 3-01《涨水》`levee_morning`） | `04_engine/renpy/low-water/game/video/bg01_gauge_morning_loop.webm` | 577,803 | `4a10d38cfc0f079aa25a37d0a15d9c69532eee67257d03e24d437aad86197983` | AI 生成（`video_generation` seedance_2.0_fast，2026-12-19；源 NA-81）+ ffmpeg libvpx-vp9 去音轨转码（2026-12-20，D-066）· demo 临时资产 · 后续打磨逐步替换 | 运行期背景（视频草稿运行期副本；非最终资产） |
| NA-120 | ink 叙事脚本（4-02 十点前；D-067：第四幕 · B 线重新谈；`main_line == "B"` 完整展开：3 主选项 ①「每天十点前发个‘在’字。我去不了也说一声。」→ `place+1`（clamp 2）②「我可能记不住。」③「一路顺风。」→ 无变化；6 微选项零变量 + 手记 3 组 + `note_self` 四选一；其他主线（A/C/空）简略背景场景：无主选项、零变量、2 微选项 + 手记 3 组；仅 CW-01；4,354 汉字 / 14 knots / B 线 192 路径 / 2 终态，非 B 线 4 路径 / 1 终态） | `01_narrative/ink/act4/4-02-ten-before.ink` | 22,252 | `8656900fbce9cc4eda737dc2e0fe994291e8eee745d8075c368f1163e9358f79` | 本项目原创（主 Agent 写稿，2026-12-20；待叙事顾问审读） | 项目自有 |
| NA-121 | ink 编译产物（JSON，4-02 十点前） | `01_narrative/ink/act4/4-02-ten-before.json` | 24,027 | `a34c742621fba89cb046035479d87c438c3559f1a1a9975146a2eaa27ecc7fca` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-122 | 生成物：Ren'Py 脚本（4-02 十点前，勿手改；含 main_line == "B" 完整展开与 else 简略背景、flag_sank 变体、note_self 四变体） | `04_engine/renpy/low-water/game/ink_generated/a4_02.rpy` | 20,135 | `38162c2bb20e2b0658b9f331490b724320384e25b7bfa310d9db9055a3d30d47` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-123 | ink 叙事脚本（4-03 一床被单；D-068：第四幕 · A 线重新谈——把“修理”换成“在场”；`main_line == "A"` 完整展开：3 主选项 ①「（把门打开。）姐，进来坐会儿吧。不过今天别收我屋子。」→ `exposure_A+1`（clamp 3）→ c_yes（沈青坐门口小板凳、不问表、只问“最近怎么样”；表先不贴；“这周就见这一次吧”）；②「（把门打开。）……也还好。」→ 无变化 → c_deflect；③「（手放在门把上，没有拧。）……我没事。被单你放门口吧。」→ `maintenance+1`（clamp 5）→ c_closed（隔门，不显示立绘）；6 微选项零变量 + 手记 3 组 + `note_self` 四选一 + `maintenance>=4` / `accuracy_A>=2` 叙述变体；其他主线（B/C/空）简略背景场景：无主选项、零变量、3 微选项 + 手记 3 组；CW-01 + CW-04；5,455 汉字 / 12 knots / 19 choices；A 线 192 路径 / 3 终态，非 A 线 8 路径 / 1 终态） | `01_narrative/ink/act4/4-03-sheet.ink` | 27,248 | `f9badaf0788f06ba52d6834f818efdc1583941203ea76ef7a749f70f376bca00` | 本项目原创（主 Agent 写稿，2026-12-20；待叙事顾问审读） | 项目自有 |
| NA-124 | ink 编译产物（JSON，4-03 一床被单） | `01_narrative/ink/act4/4-03-sheet.json` | 27,761 | `7438c2002b8c419c8dbee76f72190dbfbc09d67b5576d08b2d9593f844135074` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-125 | 生成物：Ren'Py 脚本（4-03 一床被单，勿手改；含 main_line == "A" 完整展开与 else 简略背景、maintenance>=4 / accuracy_A>=2 变体、note_self 四变体） | `04_engine/renpy/low-water/game/ink_generated/a4_03.rpy` | 23,827 | `a35075a3c7200625cd7433032d947b5d7e9a94eeab2cac84b6c981d356ede16a` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |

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
