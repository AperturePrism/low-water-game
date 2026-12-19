# 《低水位》资产清单（Asset Manifest）

| 字段 | 内容 |
|---|---|
| 版本 | v0.7（Phase 7.2 第三幕 3-03《四天》写实修订 D-042：3-03 ink 3,120→4,239 汉字，NA-65/66/67 与 NA-10 随重编译更新；结构、变量与接入不变；截图基线 48 张重生成） |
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
| NA-08 | 生成物：CW-02 占位 Ren'Py 脚本（同上） | `04_engine/renpy/low-water/game/ink_generated/cw02_stub.rpy` | 1,151 | `735b7b3804aa2f86142f291a2c7870c8af6ea4e0515fe291d57c3bfbc4b91e15` | `04_engine/tools/ink_build.mjs` 由 NA-05 生成 | 派生自 NA-05 |
| NA-09 | 生成物：ink 变量默认值（ink_vars.rpy） | `04_engine/renpy/low-water/game/ink_generated/ink_vars.rpy` | 654 | `4a58da523ff7b7de6ebcc84def77a7d49b7dd6139e66b2f5dbee25e22916494d` | `04_engine/tools/ink_build.mjs` 生成 | 派生自 NA-01 / NA-05 |
| NA-10 | 生成物：ink 源文件校验清单（sources.json） | `04_engine/renpy/low-water/game/ink_generated/sources.json` | 15,837 | `75a4e19f11ed8a7c19100a3f9e17967c01263c9e0f1c3b8e620cc2decee7e8b5` | `04_engine/tools/ink_build.mjs` 生成 | — |
| FONT-01 | 正文黑体：思源黑体 CN Regular（Source Han Sans CN，SubsetOTF） | `04_engine/renpy/low-water/game/fonts/SourceHanSansCN-Regular.otf` | 8,429,224 | `e2bc8a2e7f37474b774fff8db758681ece40bb6947a90d571bce9dd60671a8e4` | Adobe `adobe-fonts/source-han-sans` release 分支（经 jsDelivr 获取，2026-12-19） | SIL OFL 1.1（原文见 FONT-LIC-01） |
| FONT-02 | 标题衬线 / 易读宋体：思源宋体 CN Regular（Noto Serif SC，SubsetOTF） | `04_engine/renpy/low-water/game/fonts/NotoSerifSC-Regular.otf` | 11,625,800 | `e8f396decc1f0963a016a989c3d8852e863d1350996f573860a80767c83a1cd3` | Google / Adobe `googlefonts/noto-cjk` Serif/SubsetOTF/SC（经 jsDelivr 获取，2026-12-19） | SIL OFL 1.1（说明见 FONT-LIC-02） |
| FONT-LIC-01 | 思源黑体授权文件（OFL 1.1 原文） | `04_engine/renpy/low-water/game/fonts/LICENSE-SourceHanSans.txt` | 4,463 | `fcac737e761ec63dbfbdce11030a1780161920d80315edba9c8beff1c2bac5a2` | Adobe | SIL OFL 1.1 |
| FONT-LIC-02 | 思源宋体授权说明（依据上游 OFL 1.1 整理） | `04_engine/renpy/low-water/game/fonts/LICENSE-NotoSerifSC.txt` | 755 | `f7a2a52fb8a7d4f01abe46b65e7dd9a3ac87b6e8c30759c7b1411f4b1e5567b6` | 本项目整理 | SIL OFL 1.1 |


### 1.1 Phase 7.2 正式脚本（第一幕 1-01～1-08、第二幕 2-01～2-09、第三幕 3-01～3-03）登记

| ID | 类型 | 路径 | 大小（bytes） | SHA-256 | 来源 / 作者 | 授权 |
|---|---|---|---|---|---|---|
| NA-11 | ink 叙事脚本（1-01 水位标尺） | `01_narrative/ink/act1/1-01-water-gauge.ink` | 6,393 | `57b8fbf663a2f8f98611f660d78b3d89ca688e0ef5050a907ecef1edefee4cb9` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-12 | ink 叙事脚本（1-02 索书号） | `01_narrative/ink/act1/1-02-call-number.ink` | 7,242 | `6362586b06c88f08e1e811fa7aca39a0a5eacf0ed69696aa8b47b0de9aa8dde5` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-13 | ink 叙事脚本（1-04 巷口） | `01_narrative/ink/act1/1-04-alley-mouth.ink` | 6,099 | `a198fd6ea26d9442c215092dd319ee3ba0f7658d978c81ffd51d475ad3221e15` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-14 | ink 叙事脚本（1-05 下周三） | `01_narrative/ink/act1/1-05-next-wednesday.ink` | 6,041 | `4109b27ca13802c3b0fa09235ddc616d2cca3c02f93827fd96bd79bc2c415221` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-15 | ink 叙事脚本（1-06 周日的饭（A-1）） | `01_narrative/ink/act1/1-06-sunday-dinner.ink` | 11,635 | `a318e016aa038b2ecc03afcdd2e7f1601140afa9a89b0a03b7f889b149bc69ab` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-16 | ink 叙事脚本（1-07 退水的滩涂） | `01_narrative/ink/act1/1-07-exposed-mudflat.ink` | 5,420 | `1838249419e013d6817cc1bb3084a834b74e315c70c8f5167aa6eb2436211209` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-17 | ink 叙事脚本（1-08 第一格） | `01_narrative/ink/act1/1-08-first-notch.ink` | 4,812 | `d283467333c7d63c783848db8032299ffb83180cfd26ea3983f5976744460692` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-18 | ink 叙事脚本（2-01 表） | `01_narrative/ink/act2/2-01-the-table.ink` | 6,800 | `1c33ecde0657303df6b95993e9878fe5b9a5c53db253e80f039c7a47932942b9` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-19 | ink 叙事脚本（2-02 改裤脚（C-1）） | `01_narrative/ink/act2/2-02-hem.ink` | 7,093 | `5af7ecf7c1d0c786967ab53e044badb40e248a65ebeaacb529428f792b4bd65b` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-20 | ink 叙事脚本（2-03 梅雨） | `01_narrative/ink/act2/2-03-plum-rain.ink` | 6,097 | `eeb0b16aee33d00e936505647280ab9702ac7fcc9bb76499a8a75ca3637e7cda` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-21 | ink 叙事脚本（2-04 外号（B-1）） | `01_narrative/ink/act2/2-04-nickname.ink` | 7,941 | `c0ad307298ec7f64f48253b17afc835ab8f6d3cfa21c735de07fcdf2758285d0` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-22 | ink 叙事脚本（2-05 家宴（A-2）） | `01_narrative/ink/act2/2-05-family-feast.ink` | 12,598 | `a7fe5703e2b52c9d26244f3a6064866bad4eb7f9e1a63f283865659817121bb2` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-23 | ink 叙事脚本（2-06 灰线（C-2）） | `01_narrative/ink/act2/2-06-chalk-line.ink` | 7,947 | `5936511a75364f4b7e3cab51b44f34a8fad0455d6a832e92a12aa38a08595adf` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-24 | ink 编译产物（JSON，1-01 水位标尺） | `01_narrative/ink/act1/1-01-water-gauge.json` | 6,710 | `36a08c36a9a3772c3e9c89dab292a4ed5906a2215f878ce7f3403a115140df79` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-25 | ink 编译产物（JSON，1-02 索书号） | `01_narrative/ink/act1/1-02-call-number.json` | 7,290 | `75d2826e7a749290c42a3b5066cdbdf4ff7817792ac7020803d6dedf3dad3e8f` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-26 | ink 编译产物（JSON，1-04 巷口） | `01_narrative/ink/act1/1-04-alley-mouth.json` | 6,635 | `92132f962e1e6d227c46c2576cbcd3310a4dc6ea9a89964241c49d27afe87aa4` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-27 | ink 编译产物（JSON，1-05 下周三） | `01_narrative/ink/act1/1-05-next-wednesday.json` | 6,460 | `610712af103c84eed4e8db9113d2cd959b6dac798bcd808a4fb3803a18cfb27b` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-28 | ink 编译产物（JSON，1-06 周日的饭（A-1）） | `01_narrative/ink/act1/1-06-sunday-dinner.json` | 12,239 | `745d76b3ca1b516caceb84578325d891b1ee9309d3bb8b46d33560fb2e3b520e` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-29 | ink 编译产物（JSON，1-07 退水的滩涂） | `01_narrative/ink/act1/1-07-exposed-mudflat.json` | 5,526 | `a1db42b17fb1d39324183c1d30bd821ac688c528d57be6c208aa3df50298cd45` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-30 | ink 编译产物（JSON，1-08 第一格） | `01_narrative/ink/act1/1-08-first-notch.json` | 4,437 | `0a2775591e924f3ce8754d1a6fae54227ea13611699fc4ffe5b429ea32b0c06c` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-31 | ink 编译产物（JSON，2-01 表） | `01_narrative/ink/act2/2-01-the-table.json` | 7,200 | `b441017cdce6203d67a81524ac57397bb84985c52add5b5d970c067c304a9844` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-32 | ink 编译产物（JSON，2-02 改裤脚（C-1）） | `01_narrative/ink/act2/2-02-hem.json` | 7,701 | `c679387f3cc2d3d125fcac3f96a65782c1dbeee638fdaaf463a6917dcdc69d77` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-33 | ink 编译产物（JSON，2-03 梅雨） | `01_narrative/ink/act2/2-03-plum-rain.json` | 6,114 | `590dedf55dd725458bae2bf3a9ac1eec47a7629cb66ef752028b8989ce9fac8b` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-34 | ink 编译产物（JSON，2-04 外号（B-1）） | `01_narrative/ink/act2/2-04-nickname.json` | 8,552 | `a21267fd75aed1237c8094169e8a24135913b21fa6dd244811ac62c86304edfb` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-35 | ink 编译产物（JSON，2-05 家宴（A-2）） | `01_narrative/ink/act2/2-05-family-feast.json` | 12,891 | `4d5f0802e4f75aadfc1fe3fb1a21ce88a7f6199807eb435c20546514ce75f69a` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-36 | ink 编译产物（JSON，2-06 灰线（C-2）） | `01_narrative/ink/act2/2-06-chalk-line.json` | 7,123 | `84addb72bdf4655a4a6698d5f7f8c2c7b6ff63b67ece51c4aeb821e089e1e1fb` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-37 | 生成物：Ren'Py 脚本（1-01 水位标尺，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a1_01.rpy` | 6,388 | `20bb1d43e363dfba708ef96b72b52fa26395129a05532c0811c24051629cd360` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-38 | 生成物：Ren'Py 脚本（1-02 索书号，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a1_02.rpy` | 6,865 | `7c5f94c66f2aa4aa5a6476764d88e6d7ab12e014bc3c071d98327081e5ed9f58` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-39 | 生成物：Ren'Py 脚本（1-04 巷口，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a1_04.rpy` | 6,031 | `0e21fba6155bef43ba9472eab64516c3c5c05efe3665ca687ad58fa3db39cc87` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-40 | 生成物：Ren'Py 脚本（1-05 下周三，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a1_05.rpy` | 5,950 | `b3a0b69dbe1afba3e804ee9b04e4c15112492ce32915c85429c3a9270fbbfe33` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-41 | 生成物：Ren'Py 脚本（1-06 周日的饭（A-1），勿手改） | `04_engine/renpy/low-water/game/ink_generated/a1_06.rpy` | 11,295 | `3334b9e113ea41d9b959a7e55d2d7b58fac9b47d13bd7cc0ab6dd0b72555ce61` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-42 | 生成物：Ren'Py 脚本（1-07 退水的滩涂，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a1_07.rpy` | 5,009 | `832c9286e0a3247619479791aa1735dfb9a8d5840991df881693106162e33d95` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-43 | 生成物：Ren'Py 脚本（1-08 第一格，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a1_08.rpy` | 4,043 | `dfacf8531005ab533b04bf2104ebdc53c5a8851bd4a664a82ab9e8c954e9b900` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-44 | 生成物：Ren'Py 脚本（2-01 表，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_01.rpy` | 6,058 | `3a5ecdefc61b6231b80033c9f26d886fbe17e52f59ab8144f7912c42366266c2` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-45 | 生成物：Ren'Py 脚本（2-02 改裤脚（C-1），勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_02.rpy` | 6,725 | `04439163c9d56f2319339364b3c04f7385984aadeaa90719dda1f7f2dad0086b` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-46 | 生成物：Ren'Py 脚本（2-03 梅雨，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_03.rpy` | 5,328 | `96415442a93efc15ded20dad0323b599f986c08e89f4a01bc7b4a390cdf7ef2b` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-47 | 生成物：Ren'Py 脚本（2-04 外号（B-1），勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_04.rpy` | 7,672 | `85a49a2b7607dc7b99e95d282401dfeb4a290df8a22c3e66a17fc84e012aff0f` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-48 | 生成物：Ren'Py 脚本（2-05 家宴（A-2），勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_05.rpy` | 11,340 | `eb805d1141cf718d00be839bd8871a8235c42a765b80002b7120c6b0a1be51e3` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-49 | 生成物：Ren'Py 脚本（2-06 灰线（C-2），勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_06.rpy` | 6,419 | `a23d1be52b07d237ee8da7d83609f57c856d34653115735f38b85dfd2c9a71ad` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-50 | ink 叙事脚本（2-07 两点十七分） | `01_narrative/ink/act2/2-07-two-seventeen.ink` | 11,065 | `6c22b460daaad634e0bfa674c6b1f6e2da13e47aa7f65f062af05b713432af1c` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-51 | ink 叙事脚本（2-08 提前的勾／表上的空格（A-转折）） | `01_narrative/ink/act2/2-08-early-tick.ink` | 15,378 | `3223d62fd0864f471033555f257a8e37fef68cf3f072e7e0a11744f916411bc6` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-52 | ink 叙事脚本（2-09 蝉（W-1 · 第二幕幕末）） | `01_narrative/ink/act2/2-09-cicada.ink` | 9,968 | `90f0f9cb8bb146f4e9b9d2887898cbdb275c68146cc5076625aa2d0eccb049a6` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-53 | ink 编译产物（JSON，2-07 两点十七分） | `01_narrative/ink/act2/2-07-two-seventeen.json` | 10,787 | `f9d7935971c7b27fbd44996fbb070efbda5678340e18dd05bd0c49f91810da3b` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-54 | ink 编译产物（JSON，2-08 提前的勾／表上的空格（A-转折）） | `01_narrative/ink/act2/2-08-early-tick.json` | 16,336 | `d9e17343c1a3d0d4ee28a55243a786418d51a24e361f98c5a39865ea1e3cd3b6` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-55 | ink 编译产物（JSON，2-09 蝉（W-1 · 第二幕幕末）） | `01_narrative/ink/act2/2-09-cicada.json` | 10,580 | `9fc5883cd4982d6e2fa32a54b6090f13fd7d7586f70537c8e0e141290609b327` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-56 | 生成物：Ren'Py 脚本（2-07 两点十七分，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_07.rpy` | 10,176 | `dd02ac6288e71aca33955543cf48ec1bb19d8e8cec467b7e3a44a4a0bc424b10` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-57 | 生成物：Ren'Py 脚本（2-08 提前的勾／表上的空格（A-转折），勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_08.rpy` | 13,368 | `7c64dbc94345cca6e418fdf8e5963c94b92826699b84b49520ae72c68c4816d8` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-58 | 生成物：Ren'Py 脚本（2-09 蝉（W-1 · 第二幕幕末），勿手改） | `04_engine/renpy/low-water/game/ink_generated/a2_09.rpy` | 9,302 | `d19e7a9a79b859f68d833aa380d6bc67bdbc3204f71e422c2a35fbafefda3cbf` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-59 | ink 叙事脚本（3-01 涨水） | `01_narrative/ink/act3/3-01-flood.ink` | 15,820 | `8407f0233841dc7eaccaf2347845659968eacdc036bba2d8409512bffde791d3` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-60 | ink 叙事脚本（3-02 占线（[G] 选项收缩极端演示）） | `01_narrative/ink/act3/3-02-busy.ink` | 16,406 | `4baa22d907fb91359c8fb26bba89b8816ad1acc4e72d0efdda95cb988e590bd9` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-61 | ink 编译产物（JSON，3-01 涨水） | `01_narrative/ink/act3/3-01-flood.json` | 15,699 | `02ab4b9d467de76e2cbeb6b51ab6c5a076c6f4de1321b12d103e9a37ccf34170` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-62 | ink 编译产物（JSON，3-02 占线） | `01_narrative/ink/act3/3-02-busy.json` | 17,155 | `8d87e1a2de71845d5ebb8bfb4c8b6040e013620b01e8cb2f90f1199404404140` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-63 | 生成物：Ren'Py 脚本（3-01 涨水，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a3_01.rpy` | 14,519 | `3a8f04560481c7f23f3e3d08fc2b8461b342ad2355470726478508b9f0018c87` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-64 | 生成物：Ren'Py 脚本（3-02 占线，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a3_02.rpy` | 15,391 | `1a48dace8a669903545158c13182c2ebad642a32d62db20535ce23d22998f2f8` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |
| NA-65 | ink 叙事脚本（3-03 四天（B-转折）；D-042 写实修订 4,239 汉字） | `01_narrative/ink/act3/3-03-four-days.ink` | 22,069 | `6583270bd544fb7fc9bd462450010dadf3f7c64e469b6ef6496af918bf564fef` | 本项目原创（Phase 7.2） | 项目自有 |
| NA-66 | ink 编译产物（JSON，3-03 四天） | `01_narrative/ink/act3/3-03-four-days.json` | 21,374 | `10506b06ca0217336775ba293f3b4c9e8ccfbd11e61ac3ba6a32c2bc94c8db20` | inkjs Compiler 编译同名 ink（Node v22.23.2） | 派生自同名 ink |
| NA-67 | 生成物：Ren'Py 脚本（3-03 四天，勿手改） | `04_engine/renpy/low-water/game/ink_generated/a3_03.rpy` | 19,186 | `6984d1739a390470449b34995a19b6ef10e9dcbb0e8180f57536c31848ae1cee` | `04_engine/tools/ink_build.mjs` 生成 | 派生自同名 ink |

> 说明：
> - `01_narrative/` 下的 Markdown 文档属于设计文档（非运行时资产），不在此表逐条登记；如需校验可由 Git 历史保证。
> - NA-02（sample-scene.json）在 Phase 7 由 ink_build 重新编译后字节完全一致（hash 不变），无需更新。
> - v0.4：第一幕 1-06 与第二幕 2-01/2-02/2-04/2-05 仅补入变量上限 clamp（不改变任何单场路径终态）；NA-09（ink_vars.rpy）/NA-10（sources.json）随 ink_build 重跑更新；新增 NA-50～NA-58（2-07～2-09 的 ink/JSON/生成 rpy）。
> - v0.5：新增 NA-59～NA-64（3-01 涨水、3-02 占线 的 ink/JSON/生成 rpy）；NA-09（ink_vars.rpy）/NA-10（sources.json）随 ink_build 重跑更新（变量个数仍为 18）；2-07～2-09 及第一幕各文件 hash 未变。
> - v0.6：新增 NA-65～NA-67（3-03 四天 的 ink / JSON / 生成 rpy）；NA-09/NA-10 随 ink_build 更新（NA-10 sources.json 为 15,837 字节）；试读流程接入第三幕 3-01～3-03（共 19 场景）；截图基线 48 张。
> - v0.7：D-042 真实展现写实修订（3-03 正文 3,120→4,239 汉字；结构/变量/门槛不变）——NA-65（3-03 ink）/NA-66（JSON）/NA-67（a3_03.rpy）/NA-10（sources.json）随重编译更新；其余文件 hash 未变；截图基线 48 张重生成；`verify_assets.py` 校验通过。
> - 原型运行期没有图片 / 音频资产：主菜单、纸面对话框、选项、提示卡、设置面板均为引擎内纯色 + 字体绘制；音频通道已注册但 `LW_AUDIO_AVAILABLE = False`（no-op），因此 2.1–2.6 的资产仍为「未产出」。
> - 原型验收截图（48 张，运行 `renpy.sh … test <用例>` 生成；含 D-038 试读流程 3 张、D-039 2-07～2-09 3 张、D-040 第三幕 5 张、D-041 3-03 4 张）存于 `04_engine/renpy/low-water/tests/screenshots/`，属测试证据，非运行时资产，不入本表。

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
| v0.3 | 2026-12-19 | Phase 7.2 交互接入（D-038）：新增 NA-11～NA-49（13 个正式场景的 ink/JSON/生成 rpy，共 39 行）；NA-09/NA-10 随 ink_build 更新；截图基线 36 张 |
| v0.4 | 2026-12-19 | Phase 7.2 第二幕收尾（D-039）：新增 NA-50～NA-58（2-07/2-08/2-09 的 ink/JSON/生成 rpy）；1-06、2-01/02/04/05 补变量上限 clamp 并同步 hash；NA-09/NA-10 更新；试读流程接入 2-07～2-09（CW-07 提示卡） |
| v0.5 | 2026-12-19 | Phase 7.2 第三幕开篇（D-040）：新增 NA-59～NA-64（3-01 涨水、3-02 占线 的 ink/JSON/生成 rpy）；NA-09/NA-10 随 ink_build 更新；试读流程接入第三幕 3-01～3-02（共 18 场景）；截图基线 44 张 |
| v0.6 | 2026-12-19 | Phase 7.2 第三幕 3-03《四天》（D-041）：新增 NA-65～NA-67（3-03 四天 的 ink / JSON / 生成 rpy）；NA-09/NA-10 随 ink_build 更新（NA-10 sources.json 变更为 15,837 字节）；试读流程接入第三幕 3-01～3-03（共 19 场景）；截图基线 48 张 |
| v0.7 | 2026-12-19 | D-042 真实展现校准：3-03《四天》写实修订（3,120→4,239 汉字；结构 / 变量 / 门槛 / 结算未动）；NA-65 / NA-66 / NA-67 / NA-10 随重编译更新；48 张截图基线重生成；`verify_assets.py` 通过 |
