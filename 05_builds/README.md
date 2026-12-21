# 05_builds · 构建产物与运行说明

版本：`v1.34`（`0.1.0-prototype`；**D-090 素材打磨第十轮：最后 6 张专属背景 + 6 段微动 + 17 条新表情 cue + 6 条语音**（用户「待决定决策:选A / 继续按你的下一轮建议往下做」→ ① 6 张场景专属背景（`bg_08g_tailor_closed_autumn` / `bg_08h_tailor_halfopen` / `bg_08i_tailor_summer` / `bg_09e_sister_home_summer` / `bg_11h_dike_late_autumn` / `bg_04e_room_winter`）+ 6 段微动循环（NA-359～NA-370：3-04 裁缝铺初秋关门 / 3-04 卷帘门半开 + 4-01 店内 / 2-09 裁缝铺夏末午后 / 2-09 姐姐家夏末周六中午 / 4-07 E-0 安澜堤十月底 / 4-07 E-B2 单间秋末；`scene_visuals.rpy` 新增 6 个 `Movie` 定义、`LW_VISUAL_BG` a3_04 换新、`lw_visual_on_label` 7 处换景，背景 PNG 38 → **44 张** / 定义 39 → **45 个** / WebM 39 → **45 段**，运行时引用 **43 种**背景，旧 `bg_sister_home` / `bg_tailor_open` 退居备选）；② 表情 cue 172 → **189 条**（+17：林秀兰 5 / 沈青 5 / 许野 4 / 老吴 3）；③ 6 条新语音（NA-371～NA-376：林秀兰 4 / 沈青 1 / 许野 1；语音 72 → **78 条**、`LW_VOICE_TEXT_CUES` 67 → **73 条**、`LW_AUDIO_MIX_DB` 103 → **109 条**）；④ 新增 t75 `lw_t75_d090_polish`（截图 167～174），全局计数断言与 12 行旧背景断言同步；lint EXIT=0（**64 images / 143 menus / 43 screens**），全量 **75 用例 75/75 PASSED**；manifest v0.41 verify_assets **379 项**通过 / 失败 0；发行包 v1.34：mac + pc zip + APK 重建）。D-089 第九轮见 §17、`00_docs/asset-manifest.md` §1.18；D-073 / D-084 边界不变：不送审、不发布试玩、不回收试玩反馈、未开始替换 AI 素材；第一幕 8 场 + 第二幕 9 场 + 第三幕 9 场 + 第四幕 8 场共 **33 场景 / 101,844 汉字 / 7 结局**｜生成日期：2026-12-22｜对应 `main`：D-090 提交（`git log`）

> `05_builds/dist/` 下的 zip 为构建产物，按 `.gitignore` **不入 Git**（仅保留本 README / `.gitkeep`）。换机后按下方“重新构建”一条命令可复现。

## 1. 已有产物（`05_builds/dist/`）

| 文件 | 大小（bytes） | SHA-256 | 说明 |
|---|---|---|---|
| `low-water-0.1.0-prototype-mac.zip` | 266,006,145 | `57f3821006004aa971b0cf74b646c931ff9a5e870220844b28b05cd580db944d` | macOS 应用包 `low-water.app`（显示名「低水位」，应用图标 `icon.icns` + `window_icon.png`，未签名、未公证；**v1.34 解压至 `/tmp/lw_verify_v134`、`testzip()` None；本轮启动实测未复验（进程停在 dyld 入口、RSS 32 KB 未增长、无 traceback 输出，疑与本机会话 / 系统策略阻断新 GUI 进程有关；v1.33 启动实测通过 D-089）**；1,910 entries，`testzip()` None；33 场景全量 + 78 条语音 / 31 条音频草稿 / 18 张立绘 / 45 段 WebM 微动背景） |
| `low-water-0.1.0-prototype-pc.zip` | 271,002,596 | `9aad67ab211baa2b5fea43db91e5cf1fd0ba104a15a992273c11b245d193ce9a` | PC 包：Windows（`low-water.exe`，已嵌入 7 个尺寸的 `icon.ico`）+ Linux（`low-water.sh`）；1,926 entries，`testzip()` None；内容同 mac 包（D-090 新增 6 背景 / 6 微动 / 6 语音已入包）；未在 Windows / Linux 实机双击（PB-12 保留） |
| `com.apertureprism.lowwater-0.1-release.apk` | 280,130,992 | `ad706af711c3f6c404fd92b7ee68be086bf1929b6d99d1002e47b8dd9a15e1cc` | **Android 包（v1.34 重建，D-083 起接入）**：包名 `com.apertureprism.lowwater`、应用名「低水位」、versionName `0.1` / versionCode `1797871723`；minSdk 23 / targetSdk 36 / compileSdk 36；ABI arm64-v8a / armeabi-v7a / x86_64；630 entries，`apksigner verify` v1+v2+v3 通过；包内 78 条语音（含 D-090 新 6 条）/ 31 条音频草稿 / 18 张立绘 / 44 张背景 / 45 段 WebM；真机未测（PB-13） |

校验命令（macOS）：

```bash
cd 05_builds/dist
shasum -a 256 low-water-0.1.0-prototype-*.zip
```

两个包均通过 Python `zipfile.testzip()` 完整性检查（mac 1,910 条目 / pc 1,926 条目，`testzip()` 返回 `None`），均含 `game/ink_generated/a4_01.rpy(c)`～`a4_08.rpy(c)`、**44 张背景 PNG / 45 个背景 image**（`scene_visuals.rpy` 全部以 `Movie` 播放 `game/video/` 下的 45 段 WebM；D-090 新增 6 张：`bg_tailor_closed_autumn` / `bg_tailor_halfopen` / `bg_tailor_summer` / `bg_sister_home_summer` / `bg_dike_late_autumn` / `bg_room_winter`）、**18 张立绘**（`ch_shenqing_*` / `ch_linxiulan_*` / `ch_xuye_*` / `ch_laowu_*`；D-089 新增 `ch_shenqing_smile` / `ch_laowu_smile`）、**45 段 WebM**（D-090 新增 6 段：`bg08g_tailor_closed_autumn_loop` / `bg08h_tailor_halfopen_loop` / `bg08i_tailor_summer_loop` / `bg09e_sister_home_summer_loop` / `bg11h_dike_late_autumn_loop` / `bg04e_room_winter_loop`）、`game/gui/window_icon.png`、`game/audio/drafts/` 28 条 MP3（BGM-A/B、BGM-C L1/L2、环境 11 条、SFX 13 条）与 `game/audio/voice/` 78 条 MP3（D-090 新增 6 条：`v_lin_a209_buttons` / `v_lin_a304_halfday` / `v_lin_a304_tired` / `v_lin_a401_door` / `v_shen_a209_soup` / `v_xu_a209_spiral`，已退役的 `v_lin_a206_now.mp3` 不在包内），且已排除项目 `game/testcases.rpy(c)` 与项目 `tests/` 目录；mac 包内 `low-water.app/Contents/Resources/icon.icns` 与工程 `icon.icns` 逐字节一致，`window_icon.png` 与工程一致。

## 2. 运行方式

**macOS**
1. 解压 `low-water-0.1.0-prototype-mac.zip`，得到 `low-water.app`。
2. 双击运行。因包未签名/未公证，若系统提示“无法验证开发者”，请右键 `low-water.app` →「打开」→ 再点「打开」（或终端执行 `xattr -dr com.apple.quarantine low-water.app`）。
3. 进入：主菜单「开始」（D-084 起唯一入口，直接进入完整四幕，不再先走 1-03 最小原型）→ 开场总警告（可看完整清单）→「按推荐设置开始 / 我准备好了，开始」→ 第一幕章节卡（第一幕 1-01～1-08 / 第二幕 2-01～2-09 / 第三幕 3-01～3-09 / 第四幕 4-01～4-08，共 33 场景，可按序或任选）→ 逐场阅读；涉及 CW 场景先出提示卡（CW-07 2-07 首现，3-03 四天同走 CW-07 模板 A、可跳过只看摘要；3-02 占线走 CW-04 三档；3-04 / 3-05 / 3-06 / 3-07 仅 CW-01 直接播放；4-03 走 CW-04 三档；4-04 仅 CW-01）；3-08 为 CW-02 模板 B（默认跳过显示摘要，允许播放后按当前权重分沈青 / 许野 / 林秀兰 / 老陈四变体）；4-07 后弹七结局卡，4-08 后进入结束屏「这一遍读完了」（显示 33 个正式场景 + 示例场景 1-03、七个结局之一，并有「求助资源」按钮）。

**Windows**
1. 解压 `low-water-0.1.0-prototype-pc.zip` 到任意目录。
2. 双击 `low-water.exe`（位于 `low-water-0.1.0-prototype-pc/`）。

**Linux**
1. 解压 `low-water-0.1.0-prototype-pc.zip`。
2. 在 `low-water-0.1.0-prototype-pc/` 下执行 `./low-water.sh`（如无权限先 `chmod +x low-water.sh`）。

**Android（APK）**
1. 把 `com.apertureprism.lowwater-0.1-release.apk` 传到 Android 手机（Android 6.0 / API 23 及以上，建议 arm64 机型）。
2. 允许「安装未知来源应用」后点击安装；首次启动会解压游戏数据，耐心等几秒。
3. 游戏为横屏；触屏快捷栏、选项与设置与桌面版一致（同包 78 条语音 / 31 条音频草稿 / 18 张立绘 / 45 段微动背景）。
4. 这是本地调试签名（`CN=Low Water Demo`）的 demo 包，未上架、未送审；**尚未在真机 / 模拟器实测**（PB-13），如遇安装或存档问题请记入 `07_playtest/bug-log.md`。

**操作速查**
- 鼠标左键 / 空格 / 回车：推进对话；点击选项按钮做选择。
- 底部快捷栏（从左到右）：我现在需要离开 · 阅读与内容设置 · 回退 · 历史 · 快进 · 自动 · 存档 · 快存 · 快读。
- 「此刻」手记（D-045 / D-048）：右上角折角便签「此刻」，点击 / `H` / 手柄 Y 打开；词条整组变化时自动浮出旧词条（划线）+ 新词条 1.6 秒（可在「阅读与内容设置 → 「此刻」手记自动翻开」关闭）。便签底部「我现在……」可点三词卡（还撑得住 / 说不清 / 不太行）、自由写 ≤12 字或留空；不显示任何数字、进度、图标或提示音。`H` 原“隐藏对话框”改由鼠标右键等其它绑定承担。
- 主菜单：开始 / 读取存档 / 设置 / 阅读与内容设置 / 求助资源 / 退出。
- `Esc`：打开游戏菜单（首位为「我现在需要离开」）。
- `F9`：开发态调试面板（仅源码 `renpy.sh` 运行时 `config.developer` 为真可见；发行包中不显示）。
- 内容与设置：主入口「开始」= 完整四幕（第一幕 8 场 + 第二幕 9 场 + 第三幕 9 场 + 第四幕 8 场，共 33 场景 + 7 结局；v1.28 起不再先走 Phase 6 最小原型，1-03 示例与 CW-02 演示段仅保留在测试用 `lw_proto_start`）。设置最小集：字号 100/125/150/175%、行距、黑体/宋体、文字速度、自动推进、跳过已读开关、减少动效、主音量/音乐/音效/语音、CW-02/CW-04 跳过策略、场景前提示卡开关、提示卡 15 秒超时自动跳过、「此刻手记」自动翻开（SET-20）、音乐 / 环境 / 音效草稿（AI 生成 · 临时资产，SET-21）、角色语音草稿（AI 合成音色 · 临时资产，SET-22）、求助资源页（已填入 2026-12-19 核实的 12356 等条目，见 `06_reference/crisis-resources.md`）。无最终音频 / 最终美术：按 D-060 全 AI 口径，运行期素材全部为 AI 生成临时资产并逐项登记（26 张背景 PNG + 27 段 WebM 微动 / 13 张立绘 / 31 条音频草稿 / 48 条语音；BGM-C《低水位夜》被版权相似性检查拦截未重试，夜戏用 `amb_night_low` + BGM-A）。

## 3. 重新构建

工作目录：仓库根 `low-water-game/`；SDK：`~/Applications/renpy-8.6.2-sdk/`（Ren'Py 8.6.2）。

```bash
# 1) 重建 ink 生成物（ink → inkjs JSON → Ren'Py .rpy）
node 04_engine/tools/ink_build.mjs

# 2) 资产 hash 校验（应为：校验通过 379 项、失败 0，manifest v0.41）
python3 04_engine/tools/verify_assets.py

# 3) lint（应为 0 error）
~/Applications/renpy-8.6.2-sdk/renpy.sh "$PWD/04_engine/renpy/low-water" lint

# 4) 构建 macOS 包 与 PC 包（Windows + Linux）
~/Applications/renpy-8.6.2-sdk/renpy.sh ~/Applications/renpy-8.6.2-sdk/launcher distribute "$PWD/04_engine/renpy/low-water" --package mac --destination "$PWD/05_builds/dist" --no-update
~/Applications/renpy-8.6.2-sdk/renpy.sh ~/Applications/renpy-8.6.2-sdk/launcher distribute "$PWD/04_engine/renpy/low-water" --package pc  --destination "$PWD/05_builds/dist" --no-update

# 5) 构建 Android APK（需 JDK 21；RAPT 的 Sdk/ 位于 ~/Applications/renpy-8.6.2-sdk/rapt/Sdk；keystore 在工程根、不入 git）
#    注意：工程路径含中文（光圈棱镜），RAPT 自动写 key.store 会被 Java 按 ISO-8859-1 读成乱码 →
#    android.json 设 "update_keystores": false，并手工把 ~/Applications/renpy-8.6.2-sdk/rapt/project/{local,bundle}.properties
#    的 key.store 写成 \uXXXX 转义（RAPT 重装 / 重建 rapt/project 后需重做一次）。
JAVA_HOME=/opt/homebrew/opt/openjdk@21 ~/Applications/renpy-8.6.2-sdk/renpy.sh ~/Applications/renpy-8.6.2-sdk/launcher android_build "$PWD/04_engine/renpy/low-water" --destination "$PWD/05_builds/dist"
```

自动化验收（全量 **75 条用例**，最新清单以 `04_engine/renpy/low-water/game/testcases.rpy` 的 `^testcase ` 行为准；下方为早期最小集示例，单条执行：`~/Applications/renpy-8.6.2-sdk/renpy.sh "$PWD/04_engine/renpy/low-water" test <testcase> --overwrite-screenshots`；截图输出到 `04_engine/renpy/low-water/tests/screenshots/`，重跑前先清空该目录）：

```bash
for t in lw_t01_boot lw_t02_honest lw_t03_perform lw_t04_skip_and_leave lw_t05_settings \
         lw_t06_settings_bottom lw_t07_cw04_skip_summary lw_t08_prompt_cards_off lw_t09_big_font \
         lw_t10_midtruth lw_t11_q3_decline_low_exposure lw_t12_q3_accept lw_t13_font175 lw_t14_pb08 \
         lw_t15_reading_smoke lw_t16_act2_tail_smoke lw_t17_act3_smoke lw_t18_act3_shrink \
         lw_t19_act3_turn lw_t20_act3_sank lw_t21_act3_cdoor lw_t22_act3_cdoor_gate \
         lw_t23_note_card lw_t24_act3_patrol lw_t25_act3_patrol_silent lw_t26_act3_receded \
         lw_t27_act3_blank_table_yes lw_t28_act3_blank_table_motive lw_t29_act3_blank_table_deny \
         lw_t30_audio_draft lw_t31_phase_b_art lw_t32_cw02_scene_skip lw_t33_cw02_scene_play \
         lw_t34_act3_lowest_notch_none lw_t35_act3_lowest_notch_tie \
         lw_t36_act4_wooden_sign lw_t37_asset_full \
         lw_t38_act4_ten_before lw_t39_act4_ten_before_other \
         lw_t40_act4_one_sheet lw_t41_act4_one_sheet_other \
         lw_t42_act4_workbench_take lw_t43_act4_workbench_gate_fail \
         lw_t44_act4_workbench_other lw_t45_asset_expand \
         lw_t99_reset_defaults; do
  ~/Applications/renpy-8.6.2-sdk/renpy.sh "$PWD/04_engine/renpy/low-water" test "$t" | tail -1
done
```

> 注意：重跑带截图用例前请先清空 `04_engine/renpy/low-water/tests/screenshots/`（同名截图会做像素比对）；`lw_t99_reset_defaults` 必须最后执行，把本机存档目录中的 persistent 设置恢复默认。

## 4. 验收结果摘要

- PB-01 ~ PB-12：**通过 10 项**；**部分通过 2 项**（PB-10 离开屏无单独一键静音、当前用设置页主音量条，资源页已核实填入；PB-12 已补 macOS 发行包解压后实机启动验证（D-050 / D-051，两次均进入主菜单、无 `traceback.txt`），但 app 仍未签名、Windows / Linux 未做双击实机记录）。逐项证据见 `00_docs/phase7-report.md` v1.1 与 `07_playtest/bug-log.md` BUG-001。
- 自动化用例：**75 条（t01~t75 + t99）全部 PASSED**（0 失败；D-090 全量逐用例重跑实测，单例日志 `/tmp/lw_d90_percase.txt`；最新自检 t75 `lw_t75_d090_polish` 截图 `167-t75-d090-bg-sister-home-summer.png`～`174-t75-d090-laowu-tired.png` 共 8 张；`--overwrite-screenshots` 重建基线）。
- `renpy lint`：通过（EXIT=0；**143 menus / 64 images / 43 screens / 3,682 dialogue blocks / 118,785 characters**，0 error；D-090 实测）。
- `routes.py`：ink 叶子路径与 `ink_paths.mjs` 覆盖全库 31 个 ink 文件（4-01 默认态 128 路径 / 2 终态；4-02 默认态（非 B）4 路径 / 1 终态；4-03 默认态（非 A）8 路径 / 1 终态；4-04 默认态（非 C）16 路径 / 1 终态）；r1–r5 代表路径终态与 Ren'Py 实测一致。3-09 专项走查 150,192 断言 PASS；4-01 专项矩阵 12,288 runs / 159,744 断言 0 失败；4-02 专项矩阵 9,288 runs / 124,848 断言 0 失败；4-03 专项矩阵 18,624 runs / 277,248 断言 0 失败；4-04 专项矩阵 8 组状态 / 1,871 断言 0 失败（C 线 192 路径 / 2 终态，门槛失败 128 路径 / 1 终态，非 C 线 16 路径 / 1 终态）。
- `verify_assets.py`：**校验通过 379 项、失败 0**（`00_docs/asset-manifest.md` v0.41；D-090 新 NA-359～NA-376 共 18 项 + 更新 NA-99 / NA-160 / NA-163 三项 hash）。
- 构建环境：Ren'Py 8.6.2.26112614，macOS，本机外部 SDK `~/Applications/renpy-8.6.2-sdk/`。

## 5. 已知限制与待确认项

1. macOS 包**未签名、未公证**，`CFBundleIdentifier` 仍为模板默认 `com.domain.game`（正式发试玩包前应改为 `com.lowwater.game` 并处理签名）。
2. macOS 解压后的 `.app` 已实机启动验证通过（D-050 修 `guisupport.rpy` 的 `gui7` 导入后、D-051 接入 3-05 后、D-053 接入 3-06 后、D-054 / D-055 后的 v1.11、D-056 后的 v1.12、D-059 后的 v1.13、D-062 后的 v1.14、D-063～D-066 后的 v1.15、D-067 后的 v1.16、D-068 后的 v1.17、D-069 后的 v1.18 最终包，均进入主菜单且无 `traceback.txt`；v1.18 于 `/tmp/lw_verify_v118` 启动 10 秒存活 `ALIVE=1`；v1.31 于 `/tmp/lw_verify_v131` 启动存活 20 s；v1.32 于 `/tmp/lw_verify_v132` 启动存活 22 s；v1.33 于 `/tmp/lw_verify_v133` 启动存活 24 s；v1.34 解压 `/tmp/lw_verify_v134` 完整，但启动复验未通过——进程停在 dyld 入口（RSS 32 KB、无 traceback），疑与本机会话 / 系统策略有关，留待下轮在有界面会话复测）；Windows / Linux 包尚未实机双击启动。
3. Android 已构建（D-083 起接入，v1.34 重建，PB-13 真机未测）；iOS / Web 未构建。
4. 无最终音频 / 美术资产（D-060 / D-069 全 AI 口径：demo 与可预见首版全部使用 AI 素材与 AI 制作，不设人工画师 / 配音 / 混音，后续打磨逐步替换）：`LW_AUDIO_AVAILABLE = False`；运行期音频草稿 **31 条**（BGM-A、BGM-B《关系》、BGM-C《低水位夜》双分层 L1/L2、环境循环 14 条含 `amb2` 第二层 3 条、SFX 13 条）+ 角色语音 **78 条**（AI 合成虚构音色，独立开关 SET-22，默认开；D-090 新增 6 条）；BGM-C 由程序化合成（非生成式模型 / 非采样）；BGM 仍单轨（`maintenance` 缓降作用于整轨为近似）；MP3 播放器层循环接缝待人工试听复核。美术为 **AI 生成 · demo 临时资产 · 后续打磨逐步替换**：**44 张背景**（全部以 `Movie` 接入 45 段 5 s 微动循环 WebM；D-090 新增 6 张）、**18 张立绘**（沈青 5 / 林秀兰 4 / 许野 4 / 老吴 5，含 D-089 新增 `ch_shenqing_smile` / `ch_laowu_smile`）；AI 图仅用于 demo 临时资产，`02_art/final/` 留正式替换稿。
5. 求助资源页已填入 2026-12-19 核实的热线条目（12356、北京市心理援助热线、希望24热线、12355、紧急 110/120；来源见 `06_reference/crisis-resources.md`，每次发版前复核）；分级 16+ 拟议未复核（V-06）；叙事顾问未引入（V-04）。
6. 设置面板仅为 `accessibility-spec.md` 的最小集合，不含 TTS、改键、文本历史字号/背景不透明度等。
7. 四个关键决策（D-101 ~ D-104）已于 2026-12-19 获用户追认（“按你计划执行”）。
8. 新密度（手记 + 微选项）目前覆盖 3-04～3-09 与 4-01 / 4-02 / 4-03 / 4-04 共 10 场（4-04：C 线 3 主选项 + 6 微选项零变量 + 手记 3 组 + `note_self` 四选一 + `maintenance>=4` / `flag_c3_took` 叙述变体；非 C 线无主选项、零变量、4 微选项 + 手记 3 组；4-03：A 线 3 主选项 + 6 微选项零变量 + 手记 3 组 + `note_self` + `accuracy_A>=2` / `maintenance>=4` 变体，非 A 线无主选项、零变量、3 微选项 + 手记 3 组；4-02：B 线 3 主选项 + 6 微选项 + 手记 3 组 + `note_self` + `flag_sank` 变体，非 B 线无主选项、2 微选项 + 手记 3 组；4-01：2 主选项 + 6 微选项零变量 + 手记 3 组 + `note_self` 四选一；3-07：三主选项 + `accuracy_A` 判定 / 唯一 −1 例外 + 6 微选项 + 手记 3 组 + `note_self`；3-08：CW-02 零变量；3-09：4 主选项 + 6 微选项 + 手记 3 组）；试读其余 18 场尚未回补；手记无音效（有意为之），手柄 Y 与屏幕阅读器 TTS 尚未实机验证。
9. 3-05 / 3-06 / 3-07 / 3-09 / 4-01 / 4-02 / 4-03 / 4-04 的 `note_self` 引用目前仅在 Ren'Py 自动化（t24–t29 / t34 / t36 / t38 / t40 / t42～t44）与 `lw_gate7.mjs` / `lw_gate8.mjs` / `lw_gate9.mjs` / 4-01 / 4-02 / 4-03 / 4-04 专项矩阵中验证，正式试玩中的实际观感待下一轮体验反馈；3-07 ③「我没有。」的 `accuracy_A−1` 已经用户 D-058 确认保留（列入待顾问确认 ㊷，后续如顾问认为有“扣分感”再评估）；3-08 / 3-09 / 4-01 / 4-02 / 4-03 / 4-04 列入**待叙事顾问审读**（V-04 未闭环）。
10. 画师子 Agent 交付包的 PSD 写入器在冻结时仍有结构校验问题（PSD 可能无法被严格解析器打开），且外部 PSD 分层为 AI 单图近似分层；外部 `/Users/coldbreeze/LowWaterAssets/phase-b/` 保留源文件（与仓库交付包清单存在 6 条不一致，不进 Git），留待后续打磨重建，不阻塞运行期试玩。

## 6. v1.22（D-075～D-078 设计重做合并 main）

- 分支：`design/dark-water`（D-075 `cecac2a` / D-076 `c7623d8` / D-077 `3614df7` / D-078 `6df3bff`）已合并入 `main`（fast-forward，main 原 HEAD `878b13a`）；本节只记合并后相对 v1.21 的变化，D-075～D-078 细节见 `00_docs/decision-log.md`。
- 界面（D-075）：`ui_styles.rpy` 拆「记录层（纸色）/ 世界层（暗水面）」两套色板；主菜单、对话框、选项、快捷栏、导航 / 游戏菜单 / 历史 / 确认框、结局卡、结束屏改为暗水面深色；选项条为半透明深色 + 左侧水尺刻线（480–860 px，有背景图靠左 x=64）。
- 画面（D-075）：`04_engine/tools/grade_assets.py` 统一调色 11 张背景 + 4 张立绘（降饱和 0.74 / 轻偏冷 / 暗角 / 细颗粒）。
- 声音（D-075）：`audio_layers.rpy` 新增 `LW_AUDIO_MIX_DB` 混音表（BGM −23 / 环境 −25 / 音效 −22 / 语音 −17 LUFS），线性 `relative_volume`，不改文件、不重编码、不破坏循环接缝。
- 文本与机制（D-075～D-078）：全库 138 个选项块假选项审计 **THIN 0**（OK 137 / STATE 1 / IDENTICAL 0；D-075 基线 99 处 THIN 累计清零 99 处）；四幕格言扫描完成（D-076 前三幕 6 处 / D-077 4-01～4-04 3 处 / D-075 4-06 与 4-08 若干）；4-08 撤对称收束改 9 支平铺独立收束；全库 **101,844 汉字**。
- 校验：ink_build 35 文件 / ink_check 0 失败 / ink_paths 33 场景 ALL OK / `test_finale_variants.mjs` 72 路径 ALL PASS / lint EXIT=0（3,635 dialogue blocks / 117,528 characters / 143 menus / 17 images / 43 screens）/ 全量 64 用例 64 / 64 通过 / `verify_assets.py` 204 项（manifest v0.29）。
- 包：`low-water-0.1.0-prototype-mac.zip` 116,431,881 B `8274272d…`（1,743 entries；macOS 解压启动约 50 秒存活 `ALIVE=1`，无 traceback）；`low-water-0.1.0-prototype-pc.zip` 122,261,408 B `24a94167…`（1,759 entries；未在 Windows / Linux 实机双击，PB-12 保留）。
- 边界：D-073 不变——不送审、不发布试玩、不回收试玩反馈、不替换 AI 素材；全部美术 / 音频 / 语音仍为 AI 生成 demo 临时资产。

## 7. v1.23（D-079：v1.22 观感走查修复——此刻手记对比度 + 此刻入口深色）

- 背景：v1.22 合并 main 后逐张抽查全量测试截图（约 20 张），发现「此刻」便签纸面（`#F4EFE3`）内 6 个按钮沿用世界层 `lw_button` / `lw_small_button`（半透明白底 + 纸色字 `#E9E4D8`），在纸面上几乎不可读——D-075 拆「记录层 / 世界层」色板时漏掉的一处。
- 样式（`systems/ui_styles.rpy`）：记录层新增 `LW_RECORD_CARD = "#F4EFE3"`、`lw_color_contrast(fg, bg)`（WCAG 对比度，供 t23 断言）与记录层按钮样式 `lw_record_small_button(_text)`（纸底墨字，选中水色）/ `lw_record_primary_button(_text)`（「写下」墨色实底纸色字）/ `lw_record_button(_text)`（「合上」）；世界层按钮本体不动。
- 手记（`systems/note_card.rpy`）：便签内词卡 / 写下 / 留空 / 合上改用上述样式；输入框改固定宽度底框 `lw_note_input_frame`（修复空输入框缩成细缝）；便签内滚动条改纸面配色；175% 视口高 420 → 350、125% 380 → 360（便签底边不再压快捷栏）；右上「此刻」入口改深色底 `#0B1215CC` + 浅水色字 `LW_WATER_ACCENT`（只留打开的便签本身是纸色）。
- 测试（`game/testcases.rpy`）：t23 增对比度回归断言（墨色 ≥ 7:1、选中水色 ≥ 4.5:1）。
- 决策：主菜单副标「安澜堤，秋末。水位比往年低。」**保留不改**；「此刻」入口**改深色底**（按 backlog §4 建议代决，用户此前已授权“待决定决策直接按你的决策来”）。
- 校验：lint EXIT=0（3,635 dialogue blocks / 3,834 words / 117,528 characters / 143 menus / 17 images / 43 screens）/ 全量 64 用例 64 / 64 通过（`--overwrite-screenshots` 重建截图基线）/ `verify_assets.py` 204 项（manifest v0.30，NA-84 / NA-163 / NA-176 hash 更新）。
- 包：`low-water-0.1.0-prototype-mac.zip` 116,436,178 B `bf47decb…`（1,743 entries，`testzip()` None；macOS 解压启动运行约 2 分钟存活、无 traceback）；`low-water-0.1.0-prototype-pc.zip` 122,264,515 B `0dc17119…`（1,759 entries，`testzip()` None；未在 Windows / Linux 实机双击，PB-12 保留）。
- 边界：D-073 不变——不送审、不发布试玩、不回收试玩反馈、不替换 AI 素材；全部美术 / 音频 / 语音仍为 AI 生成 demo 临时资产。

## 8. v1.24（D-080：全场景背景补齐 + 应用图标替换）

- 背景：用户实测 v1.23 反馈「还是缺很多素材啊 而且这个 icon 有问题吧」+ 两张截图（1-03 示例纯暗底 + 默认青绿剪影图标）。审计发现 33 个试读场景中 16 个只剩 `bg paper`（a1_02 / a1_04 / a1_08 / a2_04 / a2_08 / a2_09 / a3_01 / a3_02 / a3_03 / a3_05 / a3_08 / a3_09 / a4_01 / a4_03 / a4_05 / a4_07），另 1-03 示例与 CW-02 演示段无背景；工程缺 `icon.icns` / `icon.ico`。
- 生成（AI 生成 · demo 临时资产 · 后续打磨逐步替换）：`image_gen`（seedream_5.5）15 张 2048×1152 背景（`bg_04b_room_morning` 首次 CDN 失效重生成 1 次；补生 `bg_11e_mudflat_day`）+ 1 张 1536×1536 图标原图；缩放到 1920×1080 后按 `BG_FILTER` 只对新图统一调色；原图与未调色备份归档 `~/LowWaterAssets/art_src/asset-pack-v4/`、`~/LowWaterAssets/art_src/ungraded-20261220/`。
- 接入（`systems/scene_visuals.rpy`）：image 17 → 32 张；`LW_VISUAL_BG` 33/33 全覆盖 + `s_1_03`→`bg_room_night`、`s_cw02`→`bg_dike_night`；`lw_visual_on_label` 全分支换景（a2_09 w_a/w_b/w_c/tail；a3_01 六个地点；a3_02 时段；a3_03 b_leave/tail_talk；a3_05；a4_01 alley/street/shop_door/inside；a4_02 b_msg→`bg_door7_night` + show xuye / b_stall→`bg_alley_night`；a4_05→`bg_alley_autumn`）；`systems/scene_flow.rpy` 在 `lw_play_scene_103` / `lw_play_cw02_demo` 入口调用 `lw_apply_scene_visual`。
- 微动循环：9 张重点新背景 ffmpeg zoompan 正弦微推拉 5.0 s / 1280×720 / 24 fps / VP9 静音 WebM（`bg01_dike_night_loop` 等 9 段）；其余 6 张静帧。
- 图标：`game/gui/window_icon.png` 256×256（`config.window_icon`）；工程根 `icon.icns`（mac 分发 → `low-water.app/Contents/Resources/icon.icns`）与 `icon.ico`（Win 分发嵌入 `low-water.exe`，7 个尺寸条目已核对）。
- 测试：t37 重写为全场景背景覆盖断言（33/33 + `s_1_03` / `s_cw02` + 去重 ≥ 17）+ 新背景切换断言；全量 64 用例首轮 62 通过、t45 / t46 两处过期 `bg paper` 断言改为 `bg_room_morning` / `bg_alley_autumn` 后重跑通过（64/64）；lint EXIT=0（3,635 dialogue blocks / 3,834 words / 117,528 characters / 143 menus / 32 images / 43 screens）；`verify_assets.py` 232 项（manifest v0.31，新增 NA-201～NA-228，更新 NA-99 / NA-163）。
- 包：`low-water-0.1.0-prototype-mac.zip` 165,632,195 B `f97deb6d…`（1,767 entries，`testzip()` None；macOS 解压 `/tmp/lw_verify_v124` 启动存活 >30 s、无 traceback、Dock 显示新图标）；`low-water-0.1.0-prototype-pc.zip` 170,634,952 B `9e6ea06a…`（1,783 entries，`testzip()` None；未在 Windows / Linux 实机双击，PB-12 保留）。
- 边界：D-073 不变——不送审、不发布试玩、不回收试玩反馈、未开始替换 AI 素材；全部新增背景 / 微动 / 图标均为 AI 生成 demo 临时资产。

## 9. v1.25（D-081：全量素材缺口补齐 + 能接尽接）

- 触发：用户实测 v1.24 反馈「还是缺很多素材」→ 全量审计 33 场景 + 1-03 示例 + CW-02：立绘仅 4 张（老吴无立绘、3 主角缺表情变体）、27 个背景 image 中 9 个仍是静帧 PNG、环境循环 5 条、SFX 3 条、语音 13 条。
- 生成（AI 生成 · demo 临时资产 · 后续打磨逐步替换）：6 张立绘（`ch_laowu_calm` / `ch_linxiulan_soft` / `ch_linxiulan_stern` / `ch_shenqing_firm` / `ch_xuye_soft` / `ch_xuye_tired`，900×1350 RGBA 统一立绘调色）；9 段 5.0 s / 1280×720 / 24 fps VP9 静音微动 WebM；6 条环境循环（~29.65 s，≈ −22 LUFS）、10 条 SFX（I=−20）、14 条语音（I=−16）；退役 `v_lin_a206_now.mp3`（改由 2-06 c_asked_now 文本触发 `v_lin_a206_pass.mp3`）。
- 接入（能接尽接）：`systems/scene_visuals.rpy` 27/27 背景 image 全部 `Movie`、6 个新立绘定义、`LW_VISUAL_TEXT_CUES` 文本换位 + 场景节点换立绘（a1_02 / a3_01 / a3_04 / a3_05 / a3_08 / a4_02 / a4_04 / a4_05 / a4_07）；`systems/audio_layers.rpy` 环境覆盖 35/35 场景、`LW_AUDIO_AMBIENCE_LABELS` 73 条、`LW_AUDIO_SFX_LABELS` 16 条、`LW_VOICE_TEXT_CUES` 21 条、`LW_AUDIO_MIX_DB` +30 条。
- 测试：新增 t65 素材包自检（截图 122～127）；t42 / t43 / t54～t57 立绘断言适配（offer→`linxiulan stern`、c_take→`soft`；结局整段 entry 走完后 `scene_end` 已 hide）；lint EXIT=0（3,641 dialogue blocks / 3,865 words / 117,705 characters / 143 menus / 38 images / 43 screens）；全量 65 用例 65/65 通过；`verify_assets.py` 276 项（manifest v0.32，新增 NA-229～NA-273 共 45 行，更新 NA-99 / NA-160 / NA-163）。
- 包：`low-water-0.1.0-prototype-mac.zip` 179,567,064 B `48c3008b…`（1,811 entries，`testzip()` None；macOS 解压 `/tmp/lw_verify_v125` 启动存活 28 s、无 traceback、stdout/stderr 0 error）；`low-water-0.1.0-prototype-pc.zip` 184,566,606 B `fe57c4a2…`（1,827 entries，`testzip()` None；未在 Windows / Linux 实机双击，PB-12 保留）；包内立绘 10 / WebM 27 / 音频草稿 28 / 语音 26，45 个新资产与工程逐字节一致。
- 边界：D-073 不变——不送审、不发布试玩、不回收试玩反馈、未开始替换 AI 素材；全部新增立绘 / 微动 / 音频 / 语音均为 AI 生成 demo 临时资产。


## 10. v1.26（D-082：素材打磨第二轮——老吴第二表情 + 逐句表情 cue + 高光语音 + 环境分层）

- 触发：v1.25 交付后用户「那按你的下一轮建议继续往下跑 后续你自行决策就行」→ 按 D-081 遗留项做内部打磨（不送审、不发布试玩、不回收试玩反馈、未开始替换 AI 素材；D-073 边界不变）。
- 生成（AI 生成 · demo 临时资产 · 后续打磨逐步替换）：1 张立绘 `ch_laowu_soft.png`（老吴·温和，900×1350 RGBA 统一立绘调色）+ 5 条高光语音（沈青 `v_shen_a403_notmuch` 4-03 / 林秀兰 `v_lin_a206_later` 2-06、`v_lin_a401_halfday` 4-01 / 许野 `v_xu_a301_notpush` 3-01 / 老吴 `v_wu_a302_slow` 3-02；I=−16 LUFS 单声道 96k MP3）。
- 接入：`scene_visuals.rpy` 新增 `laowu soft`、`LW_VISUAL_TEXT_CUES` 4 → 28 条逐句换表情（老吴 3 / 林秀兰 14 / 沈青 2 / 许野 5）；`audio_layers.rpy` 新增 `amb2` 叠层通道（`LW_AUDIO_OVERLAY_SCENES` 6 场景 + `LW_AUDIO_OVERLAY_LABELS` 节点级 + `lw_apply_amb_overlay`，淡入 1.5 s / 淡出 0.8 s）、`LW_VOICE_TEXT_CUES` 21 → 26 条、`LW_AUDIO_MIX_DB` +5；立绘 10 → 11 张、语音 26 → 31 条。
- 测试：新增 t66 素材打磨自检（`lw_t66_d082_polish`，截图 128～134：1-02 老吴 calm→soft、1-05 林师傅 stern→soft、3-01 许野 soft、3-02 老吴 soft、4-05 林师傅 soft；5 条新语音触发断言、`amb2` 叠层映射 / 状态键断言）；t48 适配（4-05 C 支「你不用好起来…」表情 cue → 97 / 98 截图处断言 `linxiulan calm` → `linxiulan soft`）；lint EXIT=0（3,648 dialogue blocks / 3,894 words / 117,893 characters / 143 menus / 39 images / 43 screens）；全量逐用例 66/66 PASSED；`verify_assets.py` 通过 282 项 / 失败 0（manifest v0.33）。
- 包：`low-water-0.1.0-prototype-mac.zip` 181,399,936 B `98fb3ca2…`（1,817 entries，`testzip()` None；解压 `/tmp/lw_verify_v126` 启动存活 28 s、无 traceback、stdout 无 error）；`low-water-0.1.0-prototype-pc.zip` 186,401,276 B `4648d09f…`（1,833 entries，`testzip()` None；31 条语音 / 11 张立绘均在包内，6 项新资产逐字节一致）。PC 实机双击仍待 Windows / Linux 环境（PB-12）。
- 边界：D-073 不变。


## 11. v1.27（D-083：素材打磨第三轮——老吴 stern / tired + 逐句表情 cue 扩到 86 + 6 条高光语音 + 3 条第二层环境声；首个 Android APK）

- 触发：v1.26 交付后用户「按你的下一轮建议继续往下跑 后续你自行决策就行」+「自行推进 补充:把apk也加上」→ 按 D-082 遗留项做第三轮内部打磨，并接入 Android 构建（不送审、不发布试玩、不回收试玩反馈、未开始替换 AI 素材；D-073 边界不变）。
- 生成（AI 生成 · demo 临时资产 · 后续打磨逐步替换）：2 张立绘 `ch_laowu_stern.png` / `ch_laowu_tired.png`（老吴·严肃 / 疲惫，900×1350 RGBA 统一立绘调色；立绘 11 → 13 张）+ 6 条高光语音（林秀兰 `v_lin_a202_nopush` 2-02、`v_lin_a407_three_months` 4-04 / 4-07 E-C1 / 许野 `v_xu_a305_anyway` 3-05 / 沈青 `v_shen_a307_dunno`、`v_shen_a307_tighter` 3-07 / 老吴 `v_wu_a301_wholefloor` 3-01；I=−16 LUFS 单声道 96k MP3；语音 31 → 37 条）+ 3 条独立第二层环境循环（`amb_alley_voices` 巷口街坊远景人声 29.88 s −19.7 LUFS / `amb_sewing_far` 隔墙缝纫机 59.365 s −20.0 LUFS / `amb_eaves_drip` 屋檐慢滴水 59.4 s −21.0 LUFS；音频草稿 28 → 31 条）。
- 接入：`scene_visuals.rpy` 新增 `laowu stern` / `laowu tired`，`LW_VISUAL_TEXT_CUES` 28 → **86 条**（+58：老吴 6 / 林秀兰 22 / 沈青 13 / 许野 17，按 `ink_generated/*.rpy` 原文整行唯一匹配）；`audio_layers.rpy` `amb2` 叠层改配 3 条新文件（`LW_AUDIO_OVERLAY_SCENES` 6 场景 + `LW_AUDIO_OVERLAY_LABELS` a3_01 / a3_02 / a3_04 / a4_05 节点级，系数 0.12～0.22）、`LW_VOICE_TEXT_CUES` 26 → 32 条、`LW_AUDIO_MIX_DB` +9；`options.rpy` 增 `build.classify` 把 `android-icon_foreground.png` / `android-icon_background.png` 收入 `android.dist` 根；`android.json`（NA-293）。
- Android：包名 `com.apertureprism.lowwater`，应用名「低水位」，`sensorLandscape`，权限 `VIBRATE`（+ Ren'Py 默认权限集），minSdk 23 / targetSdk 36；ABI arm64-v8a / armeabi-v7a / x86_64；`apksigner verify` v1 / v2 / v3 通过（1 签名者 `CN=Low Water Demo`）；`aapt2 dump badging` 确认 label / versionName 0.1 / versionCode 1797809991 / 横屏 / 三 ABI；mipmap `icon` / `icon_foreground` / `icon_background` 已生成（水尺图标）。本地 keystore `04_engine/renpy/low-water/{android,bundle}.keystore` 不入 git。构建坑：工程路径含中文 → `update_keystores: false` + `rapt/project/{local,bundle}.properties` 的 `key.store` 写成 `\uXXXX` 转义；首次 gradle 自动补装 build-tools 35.0.0。**未在 Android 真机 / 模拟器安装运行（PB-13）**。
- 测试：新增 t67 素材打磨自检（`lw_t67_d083_polish`，截图 135～145：1-02 老吴 tired→calm→tired、3-01 老吴 stern、3-05 许野 soft→tired→soft、3-07 沈青 worried→warm、4-01 / 3-04 林秀兰 soft、4-02 许野 soft；6 条新语音触发断言、`amb2` 新映射断言）；t47 适配（4-05 B 支两处许野 `calm` → `soft`）；lint EXIT=0（3,659 dialogue blocks / 3,938 words / 118,187 characters / 143 menus / 41 images / 43 screens）；全量逐用例 67/67 PASSED；`verify_assets.py` 通过 296 项 / 失败 0（manifest v0.34）。
- 包：`low-water-0.1.0-prototype-mac.zip` 188,161,924 B `3278a6ed…`（1,828 entries，`testzip()` None；解压 `/tmp/lw_verify_v127` 启动存活 30 s、无 traceback / errors）；`low-water-0.1.0-prototype-pc.zip` 193,162,111 B `e8052151…`（1,844 entries，`testzip()` None）；`com.apertureprism.lowwater-0.1-release.apk` 201,835,939 B `070ad4b7…`（548 entries，v1+v2+v3 签名通过，37 语音 / 31 音频草稿 / 13 立绘，D-083 新资产逐字节一致）。PC 与 Android 实机仍待对应设备（PB-12 / PB-13）。
- 边界：D-073 不变。



## 12. v1.28（D-084：修复主菜单入口「开始」→ 完整四幕 + 素材打磨第四轮——5 条高光语音 + `amb2` 叠层扩面）

- 触发：用户实测 v1.27 附截图（「原型演示结束 / 你走完了 1-03《九点四十》与 CW-02 跳过机制演示…本轮只验证最小循环」）问「体验过程这么短?」→ 定位入口遗留 bug：主菜单首位「开始」→ `label start` 仍是 Phase 6 最小原型循环，完整四幕（33 场景 + 7 结局）藏在第二个按钮「试读正式剧本」→ `Start("lw_reading_start")`。非内容体量问题（全库 3,659 dialogue blocks / 118,187 characters / 33 正式场景 + 示例 1-03 / 7 结局）。
- 入口修复：`script.rpy` `label start:` 仅 `jump lw_reading_start`；旧原型循环整体移到 `label lw_proto_start:`（仅供 t01–t14 测试，玩家不可达）；`screens.rpy` 主菜单与导航删除「试读正式剧本」按钮只留「开始」（action `Start()`），主菜单副标题改「互动叙事 · 内部 demo 0.1.0-prototype · 非完整作品」「第一幕～第四幕（至 4-08 水位）· 33 个正式场景 + 示例场景 1-03 · 7 个结局」；`systems/reading_flow.rpy` 结束屏标题「试读结束」→「这一遍读完了」，正文说明 33 个正式场景 + 示例 1-03、七个结局之一、其余六个藏在别的选择里。
- 素材打磨第四轮（AI 生成 · demo 临时资产 · 后续打磨逐步替换）：5 条高光语音（`audio_to_audio_plus` 带各角色既有参考音色；`loudnorm I=-16:TP=-1.5:LRA=11 -ar 44100 -ac 1 -b:a 96k`）——许野 `v_xu_a303_fine.mp3`（3-03「哎。……这样也挺好的。谁也不用装。」46,125 B / 3.78 s / −13.6 LUFS）、沈青 `v_shen_a403_doorstep.mp3`（4-03「姐就不进去了。你开个门，姐搁在门口就走。」75,277 B / 6.20 s / −14.5 LUFS）、沈青 `v_shen_a208_empty.mp3`（2-08「这三天……怎么都空着？怎么了？」39,228 B / 3.19 s / −15.5 LUFS）、老吴 `v_wu_a102_shelf.mp3`（1-02「催什么。书架还没刷漆呢…」114,774 B / 9.48 s / −16.7 LUFS）、老吴 `v_wu_a302_heart.mp3`（3-02「你姐啊，是真心疼你。」34,840 B / 2.84 s / −16.3 LUFS）；语音 37 → **42 条**。
- 接入：`systems/audio_layers.rpy` `LW_VOICE_TEXT_CUES` 32 → **37 条**（整行原文匹配 `ink_generated/*.rpy`）、`LW_AUDIO_MIX_DB` +5；`amb2` 叠层扩面（复用 D-083 三条独立环境声，不新增文件）：`LW_AUDIO_OVERLAY_SCENES` 6 → **8 场景**（新增 `a1_04` alley_voices 0.14 / `a1_05` sewing_far 0.20），`LW_AUDIO_OVERLAY_LABELS` +28 条（1-04、1-05、2-02 各分支、2-06 尾、4-01 各节点、4-04 各节点，总键数 58）。
- 测试：新增 `lw_t68_entry_full_story`（主菜单 →「开始」→ 开场总警告 →「我准备好了，开始」→ 第一幕章节卡 → 1-01 首个选项 → 断言不经过 `lw_proto_end`；截图 146～148）与 `lw_t69_d084_polish`（5 条新语音触发断言、`LW_VOICE_TEXT_CUES==37`、`LW_AUDIO_OVERLAY_SCENES==8`、1-04 / 1-05 / 2-02 / 4-01 / 4-04 的 amb2 切换断言）；t01–t14 改 `run Start("lw_proto_start")`、t15 改 `click "开始"`、t66 / t67 语音 cue 数 32 → 37；lint EXIT=0（3,659 dialogue blocks / 3,938 words / 118,187 characters / 143 menus / 41 images / 43 screens）；全量逐用例 **69/69 PASSED**（`--overwrite-screenshots`）；`verify_assets.py` 通过 **302 项** / 失败 0（manifest v0.35）。
- 包：`low-water-0.1.0-prototype-mac.zip` 188,450,142 B `8bb625403fcc936ea38abfc5e9166bdfd9099967ff6c842a17e51a8f504626ce`（1,833 entries，`testzip()` None；解压 `/tmp/lw_verify_v128` 启动存活 20 s、无 traceback / errors）；`low-water-0.1.0-prototype-pc.zip` 193,450,413 B `ee2360093f4c93ad220e2a9cf842ae0be3cc87546be8598cb348f03f2a2089f4`（1,849 entries，`testzip()` None）；`com.apertureprism.lowwater-0.1-release.apk` 202,156,543 B `d245706c2f450ec9e6fe23b6f8221abac4fbdb954bf6badb08f9e0322da2a121`（553 entries，v1+v2+v3 签名通过，42 语音 / 31 音频草稿 / 13 立绘）。PC 与 Android 实机仍待对应设备（PB-12 / PB-13）。
- 边界：D-073 不变——不送审、不发布试玩、不回收试玩反馈、未开始替换 AI 素材。


## 13. v1.29（D-085：素材打磨第五轮——表情 cue 扩面 86 → 127 + `amb2` 再扩面 + 6 条高光语音）

- 触发：用户「那按你的下一轮建议继续往下跑 / 后续你自行决策就行」→ 按 D-084 下一轮建议：① 逐句表情 cue 继续扩面；② `amb2` 第二层环境声扩到更多场景 / 节点；③ 补更多高光台词语音。D-073 边界不变：不送审、不发布试玩、不回收试玩反馈、未开始替换 AI 素材。
- 表情 cue 扩面（`systems/scene_visuals.rpy`，NA-99）：`LW_VISUAL_TEXT_CUES` 86 → **127 条**（+41：林秀兰 15 / 沈青 13 / 许野 13），覆盖 1-06 / 2-05 / 2-06 / 2-07 / 2-08 / 3-03 / 3-04 / 3-07 / 4-01 / 4-02 / 4-03 / 4-04 / 4-05；全部在 `ink_generated/*.rpy` 整行唯一命中，只切表情不改文本 / 变量。
- 第二层环境叠层再扩面（`systems/audio_layers.rpy`，NA-160）：`LW_AUDIO_OVERLAY_SCENES` 8 → **9**（+ `a4_03` 巷口人声 0.12），`LW_AUDIO_OVERLAY_LABELS` 58 → **68**（+10：`ink_a2_09_w_c` 缝纫机 0.20、`ink_a2_09_tail` None、`ink_a4_02_b_stall` 人声 0.10、`ink_a4_02_b_tail` / `ink_a4_02_n_walk` None、`ink_a4_05_scene_start` 人声 0.16、`ink_a4_05_a_start` / `ax_start` / `b_start` / `bx_start` None；`ink_a3_02_call3` None → 人声 0.14）；复用 D-083 三条独立环境声，不新增音频文件。
- 高光语音 6 条（AI 生成 · demo 临时资产 · 后续打磨逐步替换；`audio_to_audio_plus` 带各角色既有虚构合成音色参考 + `loudnorm I=-16:TP=-1.5:LRA=11 -ar 44100 -ac 1 -b:a 96k`）：林秀兰 `v_lin_a304_afraid.mp3`（3-04「怕就对了。」65,246 B / 5.36 s / −13.5 LUFS，混音 −3.5 dB）、`v_lin_a401_sign.mp3`（4-01「牌子还是那块牌子…」196,590 B / 16.32 s / −15.7 LUFS，−1.3 dB）、`v_lin_a206_chalk.mp3`（2-06「比划粉好…」110,699 B / 9.15 s / −15.6 LUFS，−1.4 dB）、许野 `v_xu_a303_back.mp3`（3-03「回去吧。」73,396 B / 6.05 s / −14.9 LUFS，−2.1 dB）、沈青 `v_shen_a403_days.mp3`（4-03「可上回你把话说到那个份上…」127,000 B / 10.51 s / −15.4 LUFS，−1.6 dB）、老吴 `v_wu_a301_umbrella.mp3`（3-01「你近什么近。」59,917 B / 4.92 s / −14.7 LUFS，−2.3 dB）；语音 42 → **48 条**，`LW_VOICE_TEXT_CUES` 37 → **43 条**，`LW_AUDIO_MIX_DB` 73 → **79**。
- 测试（`testcases.rpy`，NA-163）：新增 **t70 `lw_t70_d085_polish`**（计数 127 / 43 / 9 / 68、6 条语音按原文触发、3 条表情 cue 换表情、2-09 / 3-02 / 4-02 / 4-05 / 4-03 amb2 断言；截图 149）；t66 / t67 / t69 计数断言 86 → 127、37 → 43、8 → 9；lint EXIT=0（143 menus / 41 images / 43 screens）；全量逐用例 **70/70 PASSED**；verify_assets **308 项**通过 / 0 失败（manifest v0.36）。
- 包：`low-water-0.1.0-prototype-mac.zip` 189,021,781 B `320b9f3895accdddf91d0780a384793789b9c7ea0e0c13ff021347b79f671a7b`（1,839 entries，`testzip()` None；解压 `/tmp/lw_verify_v129` 启动存活 20 s、无 traceback / errors）；`low-water-0.1.0-prototype-pc.zip` 194,022,414 B `f172efde7204af1f6bb23a335f961fc61258ddbc7142cadcf77f9f8d12cace64`（1,855 entries，`testzip()` None）；`com.apertureprism.lowwater-0.1-release.apk` 202,806,519 B `bd1038e357c68e0fd26c978ce2f39b0cb231b99cf1b787879c41c33052745b30`（559 entries，versionCode 1797813632，v1+v2+v3 签名通过，48 语音 / 31 音频草稿 / 13 立绘）。PC 与 Android 实机仍待对应设备（PB-12 / PB-13）。

## 14. v1.30（D-086：素材打磨第六轮——表情 cue 补第一二幕 127 → 139 + `amb2` 补 3-06 / 4-06 / 4-07 + 6 条第四幕高光语音 + 章节卡副标去「（试读）」）

- 触发：用户「那按你的下一轮建议继续往下跑」→ 按 D-085 下一轮建议：① 逐句表情 cue 补第一二幕未覆盖节点；② `amb2` 叠层补 3-06 / 4-06 / 4-07；③ 补 6 条第四幕高光台词语音；④ 章节卡副标去「（试读）」。D-073 边界不变：不送审、不发布试玩、不回收试玩反馈、未开始替换 AI 素材。
- 表情 cue 补缺（`systems/scene_visuals.rpy`，NA-99）：`LW_VISUAL_TEXT_CUES` 127 → **139 条**（+12：老吴 2 / 许野 4 / 林秀兰 6），覆盖 1-02 / 1-04 / 1-05 / 2-02 / 2-04；全部在 `ink_generated/*.rpy` 整行唯一命中，只切表情不改文本 / 变量。原拟 13 条中 4-07 E-C2「穿坏了拿回来换。」既有第 201 行已登记（同值 `linxiulan soft`），去重后不重复登记（首跑 t71 因重复键实测 139 失败，去重后 PASSED）。
- 第二层环境叠层补节点（`systems/audio_layers.rpy`，NA-160）：`LW_AUDIO_OVERLAY_SCENES` 保持 **9**，`LW_AUDIO_OVERLAY_LABELS` 68 → **81**（+13：`ink_a3_06_street` 人声 0.16、`ink_a3_06_dike` / `mudline` / `flat` / `call` None、`ink_a3_06_tail` 人声 0.16、`ink_a4_06_tail` 人声 0.12、`ink_a4_07_e_b1` 人声 0.10、`ink_a4_07_e_c1` 缝纫机 0.18、`ink_a4_07_e_c2` 缝纫机 0.16、`ink_a4_07_e0_b` 人声 0.10、`ink_a4_07_e0_c` 缝纫机 0.18、`ink_a4_07_e0_common` None；复用 D-083 三条环境声，不新增音频文件）。
- 高光语音 6 条（AI 生成 · demo 临时资产 · 后续打磨逐步替换；`audio_to_audio_plus` 带各角色既有参考音色：沈青 / 许野 / 林秀兰 + `loudnorm I=-16:TP=-1.5:LRA=11 -ar 44100 -ac 1 -c:a libmp3lame -b:a 96k`）：沈青 `v_shen_a403_nosheet.mp3` 123,551 B / 10.22 s / −14.8 LUFS（4-03「行。先不贴。」…）、`v_shen_a403_waitmsg.mp3` 65,246 B / 5.36 s / −14.6 LUFS（4-03「……成。」…）；许野 `v_xu_a402_explain.mp3` 113,520 B / 9.40 s / −16.4 LUFS（4-02「我不问你在干嘛…」）、`v_xu_a402_always.mp3` 85,622 B / 7.06 s / −16.3 LUFS（4-02「我这边反正每天都在…」）；林秀兰 `v_lin_a401_sun.mp3` 89,383 B / 7.39 s / −16.8 LUFS（4-01「你要是不想说话，就不说…」）、`v_lin_a404_come.mp3` 37,974 B / 3.09 s / −15.9 LUFS（4-04「别跟我说你会好好干。」…）。`LW_VOICE_TEXT_CUES` 43 → **49 条**、`LW_AUDIO_MIX_DB` 79 → **85 条**；语音文件 48 → **54 条**。
- 章节卡副标（`systems/reading_flow.rpy`，NA-84）：三条 `lw_chapter_card` 副标去掉「（试读）」：`2-01 ～ 2-09` / `3-01 ～ 3-09` / `4-01 ～ 4-08`。
- 测试（`testcases.rpy`，NA-163）：新增 **t71 `lw_t71_d086_polish`**（计数 139 / 49 / 9 / 81、6 条新语音按原文触发、5 条表情 cue 换表情、3-06 / 4-06 / 4-07 amb2 断言；截图 150）；t67 / t68 / t70 计数断言 127 → 139、43 → 49、68 → 81；lint EXIT=0（143 menus / 41 images / 43 screens）；全量逐用例 **71/71 PASSED**；`verify_assets.py` 通过 **314 项** / 失败 0（manifest v0.37，NA-306～NA-311）。
- 包：`low-water-0.1.0-prototype-mac.zip` 189,491,812 B `8b617006c67c5e02df45e50c014fffffca3acc28f864b2f35dc0f3d9178717db`（1,845 entries，`testzip()` None；解压 `/tmp/lw_verify_v130` 启动存活 20 s、无 traceback）；`low-water-0.1.0-prototype-pc.zip` 194,491,683 B `af559744d1c032d496ae26373d5e5941de7d21d99f65890857d8dc0e5ebc3267`（1,861 entries，`testzip()` None）；`com.apertureprism.lowwater-0.1-release.apk` 203,334,257 B `cb11fdf1c4a2288b4d56cdcdb658a4d0a9321893591d92f23adeba56d459646d`（565 entries，versionCode 1797827997，v1+v2+v3 签名通过，包内 54 语音 / 31 音频草稿 / 13 立绘 / 27 WebM；真机未测 PB-13）。

## 15. v1.31（D-087：素材打磨第七轮——表情 cue 补第三四幕 139 → 153 + `amb2` 扩面 15 场景 / 96 节点键 + 6 条第一二幕高光语音）

- 触发：用户「那按你的下一轮建议继续往下跑 / 后续你自行决策就行」→ 按 D-086 下一轮建议：① 逐句表情 cue 补第三四幕剩余节点（3-01 / 3-02 / 3-05 / 3-08）；② `amb2` 叠层补 1-01 / 1-03 / 2-01 / 2-03 / 2-05 / 3-04 / 3-05 / 3-07 节点；③ 补 6 条第一二幕高光台词语音；④ 新增 t72 自检。D-073 / D-084 边界不变：不送审、不发布试玩、不回收试玩反馈、未开始替换 AI 素材。
- 表情 cue 补缺（`systems/scene_visuals.rpy`，NA-99）：`LW_VISUAL_TEXT_CUES` 139 → **153 条**（+14：老吴 3 / 林秀兰 2 / 许野 9），覆盖 3-01 / 3-02 / 3-05 / 3-08；全部在 `ink_generated/*.rpy` 整行唯一命中，只切表情不改文本 / 变量；3-06 / 4-06 / 4-08 无立绘，不做 cue。
- 第二层环境叠层扩面（`systems/audio_layers.rpy`，NA-160）：`LW_AUDIO_OVERLAY_SCENES` 9 → **15**（新增 `a1_01` 0.10 / `s_1_03` 0.08 / `a2_01` 0.08 / `a2_03` 0.10 / `a2_05` 0.10 / `a3_07` 0.10，全部 `amb_alley_voices`）；`LW_AUDIO_OVERLAY_LABELS` 81 → **96**（+15：1-01 六条 / 1-03 停 / 2-01 停 / 2-05 停 + 回 / 3-04 街上人声 0.14 + 门口檐滴 0.16 / 3-05 巷口 0.08 + 上堤停 + 收尾 0.08）；复用 D-083 三条独立环境声，不新增音频文件。
- 高光语音 6 条（AI 生成 · demo 临时资产 · 后续打磨逐步替换；`audio_to_audio_plus` 带各角色既有参考音色：沈青 / 许野 + `loudnorm I=-16:TP=-1.5:LRA=11 -ar 44100 -ac 1 -c:a libmp3lame -b:a 96k`）：沈青 `v_shen_a106_plan.mp3` 169,318 B / 14.05 s / −15.1 LUFS（1-06「你按表来…」）、`v_shen_a106_tick.mp3` 142,360 B / 11.80 s / −16.3 LUFS（1-06「冰箱里那张表…」）、`v_shen_a205_notalk.mp3` 117,909 B / 9.76 s / −15.9 LUFS（2-05「那……先吃饭…」）、`v_shen_a208_notlazy.mp3` 90,010 B / 7.44 s / −16.4 LUFS（2-08「你不是懒。你是怕姐。」）；许野 `v_xu_a207_cat.mp3` 83,741 B / 6.92 s / −16.5 LUFS（2-07「它也不急…」）、`v_xu_a207_curtain.mp3` 173,080 B / 14.36 s / −16.6 LUFS（2-07「我是说下了班…」）。`LW_VOICE_TEXT_CUES` 49 → **55 条**、`LW_AUDIO_MIX_DB` 85 → **91 条**；语音文件 54 → **60 条**。
- 测试（`testcases.rpy`，NA-163）：新增 **t72 `lw_t72_d087_polish`**（计数 153 / 55 / 91 / 15 / 96、6 条新语音按原文触发、表情 cue 换表情、1-01 / 1-03 / 2-01 / 2-05 / 3-04 / 3-05 amb2 断言；截图 151）；t65 / t68 / t70 / t71 计数断言 139 → 153、49 → 55、9 → 15、81 → 96；lint EXIT=0（143 menus / 41 images / 43 screens）；全量逐用例 **72/72 PASSED**；`verify_assets.py` 通过 **320 项** / 失败 0（manifest v0.38，NA-312～NA-317）。
- 包：`low-water-0.1.0-prototype-mac.zip` 190,206,937 B `c1846fb458a30f021ba8b1b3e5ee40e2fc2075e4135ef5777b8001e27ea0668e`（1,851 entries，`testzip()` None；解压 `/tmp/lw_verify_v131` 启动存活 20 s、无 traceback）；`low-water-0.1.0-prototype-pc.zip` 195,206,799 B `d46624e071b983ab1d85999353ab615bbe98c4a65456f14c2759ef688597a7ab`（1,867 entries，`testzip()` None）；`com.apertureprism.lowwater-0.1-release.apk` 204,125,386 B `7e603f6cd2a9e881892b261e46d272428fbd31d1287d77534f4d0b8c171345b4`（571 entries，v1+v2+v3 签名通过，versionCode `1797858256`，包内 60 语音 / 31 音频草稿 / 13 立绘 / 27 WebM；真机未测 PB-13）。


## 16. v1.32（D-088：素材打磨第八轮——6 张专属背景 + 6 段微动 / 3 张新立绘表情 cue 162 条 / 6 条新语音）

- 触发：用户「素材再补一补 / 现在有一些素材还是不够贴切 因为素材量不够所以一直在复用旧素材 / 然后其他的你按下一轮建议推吧」→ 按 D-087 下一轮建议推进：① 补齐复用旧素材的 6 个场景专属背景 + 1-01 早市段落独立背景，各配 1 段微动循环；② 同一句台词的状态立绘变体（3 张新表情 + cue 扩到 162）；③ 补 6 条语音（老吴 3-01 / 许野 3-05 / 林秀兰 4-04 / 沈青 4-05）；④ 新增 t73 自检。D-073 / D-084 边界不变：不送审、不发布试玩、不回收试玩反馈、未开始替换 AI 素材。
- 新背景 6 张（NA-318～NA-323；`image_gen` seedream_5.5 2048×1152 → 1920×1080 → `grade_assets.py` `BG_FILTER`）：`bg_12_lane_market.png` 3,364,207 B（堤下街·早市，1-01 `walk_lane`）、`bg_13_mudflat_dusk.png` 3,252,145 B（澜江滩涂·傍晚，1-07）、`bg_08e_tailor_afternoon.png` 3,202,060 B（秀兰裁缝铺·午后，2-02 / 2-06）、`bg_09b_sister_home_noon.png` 3,052,793 B（姐姐家·近午，3-07）、`bg_04c_room_autumn.png` 3,108,012 B（单间·初秋，4-03）、`bg_11f_dike_evening.png` 3,317,524 B（安澜堤·秋日傍晚，4-08）。
- 新微动 6 段（NA-324～NA-329；ffmpeg `zoompan` 正弦微推拉 5 s / 120 帧 / 24 fps / 1280×720 / VP9 crf 36 静音）：`bg12_lane_market_loop.webm` 188,584 B、`bg13_mudflat_dusk_loop.webm` 143,163 B、`bg08e_tailor_afternoon_loop.webm` 135,566 B、`bg09b_sister_home_noon_loop.webm` 103,147 B、`bg04c_room_autumn_loop.webm` 73,628 B、`bg11f_dike_evening_loop.webm` 172,775 B。
- 新立绘表情 3 张（NA-330～NA-332；`image_edit` 参考既有立绘只改表情 → MediaKit 去背 → 900×1350 → 统一调色）：`ch_shenqing_tired.png` 1,692,419 B（`shenqing tired`）、`ch_xuye_smile.png` 1,702,580 B（`xuye smile`）、`ch_linxiulan_smile.png` 1,748,402 B（`linxiulan smile`）；`scene_visuals.rpy` 新增 3 个立绘定义，`LW_VISUAL_TEXT_CUES` 153 → **162 条**（3 条改指新表情 + 9 条新增；新表情分布：xuye smile 6 / xuye tired 5 / shenqing tired 3 / linxiulan smile 2）；`LW_VISUAL_BG` 6 键换新背景 + `lw_visual_on_label` 增 `a1_01` 分节点换景（`bg_room_morning` / `bg_dike_morning` / `bg_lane_market`），LW_VISUAL_BG 35 键 / 去重 22 种背景。
- 新语音 6 条（NA-333～NA-338；`audio_to_audio_plus` 参考各角色既有虚构音色 + `loudnorm I=-16:TP=-1.5:LRA=11 -ar 44100 -ac 1 -c:a libmp3lame -b:a 96k`，实测按 −17 LUFS 调混音表）：老吴 `v_wu_a301_earlysleep.mp3` 248,939 B / 20.68 s / −15.7 LUFS（3-01）、`v_wu_a301_cup.mp3` 42,049 B / 3.45 s / −15.4 LUFS（3-01）；许野 `v_xu_a305_stay.mp3` 99,101 B / 8.20 s / −16.7 LUFS（3-05）、`v_xu_a305_oranges.mp3` 63,992 B / 5.26 s / −14.4 LUFS（3-05）；林秀兰 `v_lin_a404_key.mp3` 148,629 B / 12.31 s / −15.4 LUFS（4-04）；沈青 `v_shen_a405_light.mp3` 59,917 B / 4.93 s / −13.8 LUFS（4-05）。`LW_VOICE_TEXT_CUES` 55 → **61 条**、`LW_AUDIO_MIX_DB` 91 → **97 条**；语音文件 60 → **66 条**。
- 测试（`testcases.rpy`，NA-163）：新增 **t73 `lw_t73_d088_polish`**（计数 162 / 61 / 35 / 22；6 条新语音按原文触发；a1_01 分节点换景 + 6 场景新背景断言；7 条新表情 cue 断言；7 张截图 152～158）；t31 / t37 / t53 / t65 / t68 / t70 计数断言同步；lint EXIT=0（143 menus / 50 images / 43 screens）；全量逐用例 **73/73 PASSED**；`verify_assets.py` 通过 **341 项** / 失败 0（manifest v0.39，NA-318～NA-338）。
- 包：`low-water-0.1.0-prototype-mac.zip` 216,081,431 B `7400c2bb5424ca1ecc74f2388f3cb971dcf8a7e2eb778027ca0bc779cf71c28a`（1,872 entries，`testzip()` None；解压 `/tmp/lw_verify_v132` 启动存活 22 s、无 traceback）；`low-water-0.1.0-prototype-pc.zip` 221,082,786 B `45a257aecbcfea8212311ea8880693b8a6524d74829c1617ea4c93b2de7fbcc3`（1,888 entries，`testzip()` None）；`com.apertureprism.lowwater-0.1-release.apk` 230,076,922 B `0e957c7f18a50c5eacd76d39faae5d1c223945b24d1cf027f89bd28244fc807b`（592 entries，v1+v2+v3 签名通过，versionCode `1797865445`，包内 66 语音 / 31 音频草稿 / 16 立绘 / 33 WebM；真机未测 PB-13）。


## 17. v1.33（D-089：素材打磨第九轮——6 张专属背景 + 6 段微动 / 2 张新立绘表情 cue 172 条 / 6 条新语音）

- 触发：用户「继续补 / 然后按下一轮建议做完」→ 按 D-088 下一轮建议推进：① 补齐复用旧素材的 6 个场景专属背景（1-05 裁缝铺上午 / 1-06 姐姐家周日饭桌 / 2-05 姐姐家家宴 / 2-07 天井凌晨 / 3-09 单间八月 / 4-06 安澜堤十月初），各配 1 段微动循环；② 同一句台词的状态立绘变体（2 张新表情 + cue 扩到 172）；③ 补 6 条语音（林秀兰 2-06 ×2 / 3-04 / 4-07、老吴 3-01、许野 4-07）；④ 新增 t74 自检。D-073 / D-084 边界不变：不送审、不发布试玩、不回收试玩反馈、未开始替换 AI 素材。
- 新背景 6 张（NA-339～NA-344；`image_gen` seedream_5.5 2048×1152 → 1920×1080 → `grade_assets.py` `BG_FILTER`；归档 `~/LowWaterAssets/art_src/asset-pack-v9/`）：`bg_08f_tailor_morning.png` 3,261,745 B（秀兰裁缝铺·上午，1-05）、`bg_09c_sister_sunday.png` 3,050,269 B（姐姐家·周日饭桌，1-06）、`bg_09d_sister_feast.png` 3,107,863 B（姐姐家·家宴，2-05）、`bg_05e_courtyard_night.png` 2,881,265 B（天井·凌晨，2-07）、`bg_04d_room_august.png` 3,234,960 B（单间·八月白天，3-09）、`bg_11g_dike_october.png` 3,667,365 B（安澜堤·十月初，4-06）。
- 新微动 6 段（NA-345～NA-350；ffmpeg `zoompan` 正弦微推拉 5 s / 120 帧 / 24 fps / 1280×720 / VP9 crf 36 静音）：`bg08f_tailor_morning_loop.webm` 171,291 B、`bg09c_sister_sunday_loop.webm` 89,977 B、`bg09d_sister_feast_loop.webm` 107,965 B、`bg05e_courtyard_night_loop.webm` 65,359 B、`bg04d_room_august_loop.webm` 113,278 B、`bg11g_dike_october_loop.webm` 206,208 B。
- 新立绘表情 2 张（NA-351～NA-352；`image_edit` 参考既有立绘只改表情 → MediaKit 去背 → 900×1350 → 统一调色）：`ch_shenqing_smile.png` 1,695,875 B（`shenqing smile`）、`ch_laowu_smile.png` 1,479,077 B（`laowu smile`）；`scene_visuals.rpy` 新增 2 个立绘定义，`LW_VISUAL_TEXT_CUES` 162 → **172 条**（+10 新增：老吴 smile 1 / 沈青 smile 3 · worried 2 · warm 1 / 许野 tired 1 / 林秀兰 calm 1 · stern 1 + 1 条改指 老吴 `soft → smile`）；`LW_VISUAL_BG` 6 键换新背景（a1_05 / a1_06 / a2_05 / a2_07 / a3_09 / a4_06）+ `lw_visual_on_label` 增 `a4_06`（`bg_dike_october`），LW_VISUAL_BG 35 键 / 去重 **26 种**背景。
- 新语音 6 条（NA-353～NA-358；`audio_to_audio_plus` 参考各角色既有虚构音色 + `loudnorm I=-16:TP=-1.5:LRA=11 -ar 44100 -ac 1 -c:a libmp3lame -b:a 96k`，实测按 −17 LUFS 调混音表）：林秀兰 `v_lin_a206_curtain.mp3` 190,320 B / 15.79 s / −16.4 LUFS / 混音 −0.6 dB（2-06）、`v_lin_a206_bench.mp3` 86,562 B / 7.13 s / −15.0 LUFS / −2.0 dB（2-06）、`v_lin_a304_doorwatch.mp3` 151,137 B / 12.54 s / −16.0 LUFS / −1.0 dB（3-04）、`v_lin_a407_hem.mp3` 19,166 B / 1.53 s / −16.4 LUFS / −0.6 dB（4-07）；老吴 `v_wu_a301_meals.mp3` 33,586 B / 2.74 s / −16.4 LUFS / −0.6 dB（3-01）；许野 `v_xu_a407_newyear.mp3` 68,381 B / 5.64 s / −15.5 LUFS / −1.5 dB（4-07）。`LW_VOICE_TEXT_CUES` 61 → **67 条**、`LW_AUDIO_MIX_DB` 97 → **103 条**；语音文件 66 → 72 条。
- 测试（`testcases.rpy`，NA-163）：新增 **t74 `lw_t74_d089_polish`**（`label lw_test_d089_start`；计数 172 / 67 / 35 / 26；新文件可加载；6 场景新背景断言；6 条新语音按原文触发；8 条新表情 cue 断言；8 张截图 `159-t74-d089-bg-tailor-morning` ～ `166-t74-d089-laowu-smile`）；t31 / t37 / t52 / t60 / t66 场景映射断言同步；lint EXIT=0（3,674 dialogue blocks / 143 menus / 58 images / 43 screens）；全量逐用例 **74/74 PASSED**（`/tmp/lw_d89_percase.txt`）；`verify_assets.py` 通过 **361 项** / 失败 0（manifest v0.40，NA-339～NA-358）。
- 包：`low-water-0.1.0-prototype-mac.zip` 239,714,484 B `c3c53804d3b83e96cac9815779fa26f0c263b4dce5ee1f150470fa3d59e8b001`（1,892 entries，`testzip()` None；解压 `/tmp/lw_verify_v133` 启动存活 24 s、无 traceback）；`low-water-0.1.0-prototype-pc.zip` 244,712,762 B `9c874b8a2310bfe97b4a8837f67b72b1201a7a2c393af55ed9344acca1639ce5`（1,908 entries，`testzip()` None）；`com.apertureprism.lowwater-0.1-release.apk` 253,778,641 B `bbc6b8562d267ae5ba72817207648c1eee483fb051c19a36917645fed6496774`（612 entries，v1+v2+v3 签名通过，versionCode `1797865445`，包内 72 语音 / 31 音频草稿 / 18 立绘 / 38 背景 / 39 WebM；真机未测 PB-13）。

## 18. v1.34（D-090：素材打磨第十轮——最后 6 张专属背景 + 6 段微动 / 表情 cue 189 条 / 6 条新语音）

- 触发：用户「待决定决策:选A / 继续按你的下一轮建议往下做」→ 按 D-089 复用点审计推进第十轮：① 补齐最后 6 个仍共用旧背景的节点（2-09 姐姐家 `w_a` / 2-09 裁缝铺 `w_c` / 3-04 初秋关门与卷帘门半开 / 4-01 店内 / 4-07 E-0 安澜堤十月底 / 4-07 E-B2 单间秋末）专属背景与微动循环；② 表情 cue 再扩 17 条（172 → 189）；③ 补 6 条语音（林秀兰 4 / 沈青 1 / 许野 1；语音 72 → 78）；④ 新增 t75 自检。D-073 / D-084 边界不变：不送审、不发布试玩、不回收试玩反馈、未开始替换 AI 素材。
- 新背景 6 张（NA-359～NA-364；`image_gen` seedream_5.5 2048×1152 → 1920×1080 → `grade_assets.py` `BG_FILTER`；归档 `~/LowWaterAssets/art_src/asset-pack-v10/`，未调色备份 `~/LowWaterAssets/art_src/ungraded-20261222/images/bg/`）：`bg_08g_tailor_closed_autumn.png` 3,722,534 B（秀兰裁缝铺·初秋关门，3-04 默认 / c_knock_0 / c_leave / c_wechat）、`bg_08h_tailor_halfopen.png` 3,528,733 B（裁缝铺内·卷帘门半开，3-04 c_knock_1 / 4-01 店内）、`bg_08i_tailor_summer.png` 3,716,534 B（裁缝铺·夏末午后，2-09 w_c）、`bg_09e_sister_home_summer.png` 3,574,715 B（姐姐家·夏末周六中午，2-09 w_a）、`bg_11h_dike_late_autumn.png` 3,863,613 B（安澜堤·十月底落桂花，4-07 E-0）、`bg_04e_room_winter.png` 3,332,645 B（单间·秋末窗帘拉着，4-07 E-B2）；背景 PNG 38 → **44 张**。
- 新微动 6 段（NA-365～NA-370；ffmpeg `zoompan` 正弦微推拉 5 s / 120 帧 / 24 fps / 1280×720 / VP9 crf 36 静音）：`bg08g_tailor_closed_autumn_loop.webm` 772,000 B、`bg08h_tailor_halfopen_loop.webm` 577,827 B、`bg08i_tailor_summer_loop.webm` 803,328 B、`bg09e_sister_home_summer_loop.webm` 651,185 B、`bg11h_dike_late_autumn_loop.webm` 824,594 B、`bg04e_room_winter_loop.webm` 387,647 B；`scene_visuals.rpy` 新增 6 个 `Movie` 定义，`LW_VISUAL_BG` `a3_04` → `bg_tailor_closed_autumn`，`lw_visual_on_label` 7 处换景；运行时引用 **43 种**背景（`bg_sister_home` / `bg_tailor_open` 退居备选）。
- 新语音 6 条（NA-371～NA-376；`audio_to_audio_plus` 参考各角色既有虚构音色 + `loudnorm I=-16:TP=-1.5:LRA=11 -ar 44100 -ac 1 -c:a libmp3lame -b:a 96k`，实测按 −17 LUFS 调混音表）：林秀兰 `v_lin_a209_buttons.mp3` 113,520 B / 9.38 s / −17.2 LUFS / 混音 +0.2 dB（2-09 w_c）、`v_lin_a304_halfday.mp3` 142,360 B / 11.79 s / −16.3 LUFS / −0.7 dB（3-04 c_knock_1）、`v_lin_a304_tired.mp3` 87,816 B / 7.25 s / −16.1 LUFS / −0.9 dB（3-04 c_knock_0）、`v_lin_a401_door.mp3` 87,503 B / 7.23 s / −14.8 LUFS / −2.2 dB（4-01 shop_door）；沈青 `v_shen_a209_soup.mp3` 107,565 B / 8.89 s / −15.9 LUFS / −1.1 dB（2-09 w_a）；许野 `v_xu_a209_spiral.mp3` 36,720 B / 2.98 s / −16.3 LUFS / −0.7 dB（2-09 w_b）。`LW_VOICE_TEXT_CUES` 67 → **73 条**、`LW_AUDIO_MIX_DB` 103 → **109 条**；`LW_VISUAL_TEXT_CUES` 172 → **189 条**（+17：林秀兰 5 / 沈青 5 / 许野 4 / 老吴 3）；语音文件 72 → 78 条。
- 测试（`testcases.rpy`，NA-163）：新增 **t75 `lw_t75_d090_polish`**（`label lw_test_d090_start`；计数 189 / 73 / 35 / 26；6 个新背景 `loadable`；6 条新语音按原文触发；6 张新背景 + 表情 cue 抽检；8 张截图 `167-t75-d090-bg-sister-home-summer` ～ `174-t75-d090-laowu-tired`）；全局计数断言 189 / 73（各 8 处）与 12 行旧背景断言同步（t31 / t37 / t52 / t54 / t56 / t57 / t58 / t60 / t65）；lint EXIT=0（3,682 dialogue blocks / 143 menus / 64 images / 43 screens）；全量逐用例 **75/75 PASSED**（`/tmp/lw_d90_percase.txt`）；`verify_assets.py` 通过 **379 项** / 失败 0（manifest v0.41，NA-359～NA-376）。
- 包：`low-water-0.1.0-prototype-mac.zip` 266,006,145 B `57f3821006004aa971b0cf74b646c931ff9a5e870220844b28b05cd580db944d`（1,910 entries，`testzip()` None；解压 `/tmp/lw_verify_v134` 完整；本轮启动实测未复验——进程停在 dyld 入口、RSS 32 KB 未增长、无 traceback 输出，疑与本机会话 / 系统策略有关）；`low-water-0.1.0-prototype-pc.zip` 271,002,596 B `9aad67ab211baa2b5fea43db91e5cf1fd0ba104a15a992273c11b245d193ce9a`（1,926 entries，`testzip()` None）；`com.apertureprism.lowwater-0.1-release.apk` 280,130,992 B `ad706af711c3f6c404fd92b7ee68be086bf1929b6d99d1002e47b8dd9a15e1cc`（630 entries，v1+v2+v3 签名通过，versionCode `1797871723`，包内 78 语音 / 31 音频草稿 / 18 立绘 / 44 背景 / 45 WebM；真机未测 PB-13）。

| 版本 | 日期 | 变更 |
|---|---|---|
| v1.0 | 2026-12-19 | 首版：macOS 与 PC（Windows + Linux）原型包、校验和、运行与重建说明、验收摘要、待确认项 |
| v1.1 | 2026-12-19 | Phase 7.1 重建：新校验和（7fb2740）、15 条用例、求助资源已核实、PB 通过 10 项 / 部分通过 2 项 |
| v1.2 | 2026-12-19 | Phase 7.2 第二幕收尾重建（D-039）：新校验和（mac `5833870…` / pc `ccfa422…`）、试读含 2-07～2-09（共 16 场景、CW-07 提示卡）、17 条用例 / 42 断言 / 39 截图、asset-manifest v0.4（62 项） |
| v1.3 | 2026-12-19 | Phase 7.2 第三幕开篇重建（D-040）：新校验和（mac `361d405…` / pc `0920b10…`）、试读含第三幕 3-01《涨水》与 3-02《占线》（共 18 场景；3-02 走 CW-04 三档）、19 条用例 / 49 断言 / 44 截图、asset-manifest v0.5（68 项） |
| v1.4 | 2026-12-19 | Phase 7.2 第三幕 3-03《四天》重建（D-041）：新校验和（mac `05c1e25…` / pc `3b319ec…`）、试读含第三幕 3-01～3-03（共 19 场景；3-03 走 CW-07 提示卡模板 A）、21 条用例 / 51 断言 / 48 截图、asset-manifest v0.6（71 项） |
| v1.5 | 2026-12-19 | D-042 真实展现校准 · 3-03《四天》写实修订后重建：新校验和（mac `01dfedf…` / pc `1503eaf…`）；3-03 4,239 汉字（结构/变量未变）；1,568 dialogue blocks；21 条用例 / 51 断言 / 48 截图；asset-manifest v0.7（71 项） |
| v1.6 | 2026-12-19 | D-043 写实回修第一批（第一幕 7 场 + 第二幕 9 场正文补写实）后重建：新校验和（mac `db148f4…` / pc `dd57ea1…`）；act1 11,216 汉字 / act2 16,486 汉字（结构 / 变量 / 门槛 / 结算未变）；1,648 dialogue blocks；21 条用例 / 51 断言 / 48 截图；asset-manifest v0.8（71 项） |
| v1.7 | 2026-12-19 | D-044 写实回修第二批（3-01 3,287→3,772 / 3-02 2,972→3,481 汉字，仅正文）+ 新增 3-04《关着的门》（3,394 汉字，C-转折：`exposure_C>=1` 门槛、`exposure_C+1` + `accuracy_C` 判定 2/1/0、② ③ 不结算）后重建：新校验和（mac `35f81f2…` / pc `2b0fe99…`）；全库 22 个 ink 42,801 汉字；试读第三幕 3-01～3-04（共 20 场景）；`a3_04.rpyc` 入包；1,820 dialogue blocks；23 条用例 / 53 断言 / 52 截图；asset-manifest v0.9（84 项，含情绪板草稿 NA-71～NA-80） |
| v1.8 | 2026-12-19 | D-048 D-045 试点（「此刻手记」+ 微选项）后重建：新校验和（mac `3120da8…` / pc `2e24959…`）；3-04 3,394→3,979 汉字（手记 6 组词条 + 5 处微选项 + `note_self` 引用；结构 / 变量 / 门槛 / 结算未变）；新增 `systems/note_card.rpy`（NA-84）与 SET-20；24 条用例 / 56 断言 / 57 截图（新增 t23 / 53、53b–56）；lint 1,836 dialogue blocks / 33 menus / 42 screens；asset-manifest v0.11（88 项） |
| v1.9 | 2026-12-19 | D-050 修复 `guisupport.rpy` 发行包 `gui7` 启动崩溃 + D-051 接入 3-05《巡堤》（新密度：硬编码收缩旁路 + 6 处微选项 + 手记 3 组 + `note_self` 引用）后重建：新校验和（mac `a5299b4…` / pc `a3e1d28…`）；试读第三幕 3-01～3-05（共 21 场景）；26 条用例 / 59 断言 / 61 截图（新增 t24 / t25 与 `57`～`60`）；lint 1,964 dialogue blocks / 40 menus / 42 screens；asset-manifest v0.12（91 项通过）；mac 包实机解压启动无 traceback |
| v1.10 | 2026-12-19 | D-053 接入 3-06《水退了》[S] 呼吸口（无主选项 / 无结算、6 处微选项零变量 + 手记 3 组 + `note_self` 四选一；3,086 汉字 / 8 knots / 64 路径 / 1 终态）后重建：新校验和（mac `aaf020d…` / pc `02f77e5…`）；试读第三幕 3-01～3-06（共 22 场景）；27 条用例 / 60 断言 / 64 截图（新增 t26 与 `61`～`63`）；lint 2,038 dialogue blocks / 46 menus / 42 screens；asset-manifest v0.13（94 项通过）；mac 包实机解压启动无 traceback |
| v1.11 | 2026-12-19 | D-054 3-07《空白的表》（A-3）接入 + 3-06 `note_1` 修正 + D-055 音频草稿占位后重建：新校验和（mac `cbaeb915…` 63,450,019 B / pc `7a6d066a…` 69,280,088 B）；试读第三幕 3-01～3-07（共 23 场景）；31 条用例 / 61 断言 / 69 截图（新增 t27–t30 与 `64`～`68`，重建 `01`/`18`/`15`/`16`/`19`/`20` 基线）；lint 2,164 dialogue blocks / 53 menus / 42 screens；asset-manifest v0.14（99 项通过）；mac 包实机解压启动无 traceback |
| v1.12 | 2026-12-19 | D-056 Phase B 临时首版 AI 辅助美术接入（`scene_visuals.rpy`：BG-08a 于 2-02 / 2-06，沈青 warm / worried 于 3-07；立绘按 1280×720 缩放 0.52 修正裁切；设置页增 AI 辅助稿说明）+ D-057 音频草稿默认保留 + D-058 3-07 ③ / 3-06 `note_1` 确认后重建：新校验和（mac `2b67b433…` 69,362,280 B / pc `0677ccf1…` 75,192,889 B）；试读第三幕 3-01～3-07（共 23 场景）；32 条用例 / 61 断言 / 72 截图（新增 t31 与 `69`～`71`，重建 `15`–`20` 基线）；lint 2,171 dialogue blocks / 53 menus / 4 images / 42 screens；asset-manifest v0.15（111 项通过）；mac 包实机解压启动无 traceback |
| v1.13 | 2026-12-19 | D-059 3-08《坐在堤上的人》（CW-02 · 默认跳过并显示摘要）接入后重建：新校验和（mac `900a3b65…` 69,380,930 B / pc `4dc4434f…` 75,211,485 B）；试读第三幕 3-01～3-08（共 24 场景）；34 条用例 / 63 断言 / 76 截图（新增 t32 / t33 与 `72`～`75`，重建 `57` 基线）；lint 2,217 dialogue blocks / 53 menus / 4 images / 42 screens；asset-manifest v0.16（114 项通过，新增 NA-108～NA-110）；mac 包实机解压启动无 traceback |
| v1.14 | 2026-12-19 | D-062 3-09《最低的一格》（W-2 · `main_line` 锁定）接入后重建：新校验和（mac `0dbefb39…` 69,417,897 B / pc `0d00acf4…` 75,249,645 B）；试读第三幕 3-01～3-09（共 25 场景、第三幕收官）；`globals.ink` 增 `w1_pick` / `main_line`（变量 24 → 26），全库 25 个既有 JSON 因 globals 变更重编译并同步 manifest；36 条用例 / 64 断言 / 78 截图（新增 t34 / t35 与 `76`～`77`）；lint 2,316 dialogue blocks / 60 menus / 4 images / 42 screens；asset-manifest v0.17（117 项通过，新增 NA-111～NA-113）；D-060 全 AI 口径 / D-061 音频替换调研 v1.0 同步；mac 包实机解压启动 10 秒存活、无 traceback |
| v1.15 | 2026-12-20 | D-063 音频 R1（`audio_pipeline.py`：NA-94 59.400 s / −20.3 LUFS / TP −3.4 dBFS / 1,127,817 B；NA-95 133.857 s / −22.3 LUFS / TP −3.1 dBFS / 2,428,262 B）+ D-064 第四幕 4-01《木牌》接入（4,044 汉字 / 11 knots / 128 路径 / 2 终态；试读 26 场景；新增 t36）+ D-065 设置页 AI 标注 D-060 新口径 + D-066 全素材二次接入（BG-08a / 沈青立绘扩用；视频 NA-119 WebM → 3-01；3-01 急雨段雨声；新增 t37）后重建：新校验和（mac `4ecb60b1…` 72,266,698 B / pc `3a7fc0c5…` 78,100,509 B）；38 条用例 / 65 断言 / 83 截图（清空截图目录重跑实测；设置页基线重建）；lint 2,444 dialogue blocks / 67 menus / 5 images / 42 screens；asset-manifest v0.19（123 项通过，新增 NA-114～NA-119）；全库 28 个 ink 文件 63,002 汉字；mac 包实机解压启动 10 秒存活、无 traceback |
| v1.16 | 2026-12-20 | D-067 第四幕 4-02《十点前》接入（4,354 汉字 / 14 knots / 19 choices；B 线完整展开：3 主选项 ① 约定 `place+1` clamp 2 / ② ③ 无变化、6 微选项 + 手记 3 组 + `note_self` + `flag_sank` 变体；A / C / 空 简略背景：无主选项、零变量、2 微选项 + 手记 3 组；仅 CW-01，纸面底无立绘）后重建：新校验和（mac `8f780b38…` 72,307,021 B / pc `78091223…` 78,137,758 B）；试读 27 场景（第四幕章卡「4-01 ～ 4-02（试读）」）；40 条用例 / 67 断言 / 85 截图（清空截图目录重跑实测；新增 t38 `83` / t39 `84`）；lint 2,602 dialogue blocks（79,977 字符）/ 76 menus / 5 images / 42 screens；asset-manifest v0.20（126 项通过，新增 NA-120～NA-122，NA-10 更新）；全库 29 个 ink 文件 67,356 汉字；mac 包实机解压启动 10 秒存活、无 traceback |
| v1.17 | 2026-12-20 | D-068 第四幕 4-03《一床被单》接入（5,455 汉字 / 12 knots / 19 choices；A 线完整展开：3 主选项 ①「（把门打开。）姐，进来坐会儿吧。不过今天别收我屋子。」→ `exposure_A+1` clamp 3 / ②「（把门打开。）……也还好。」无变化 / ③ 不开门隔门说“我没事”→ `maintenance+1` clamp 5、6 微选项 + 手记 3 组 + `note_self` + `accuracy_A>=2` / `maintenance>=4` 变体；B / C / 空 简略背景：无主选项、零变量、3 微选项 + 手记 3 组；CW-04 三档；沈青立绘 worried / warm 扩用至 4-03，`c_closed` 不显示；t40 截图 `85` / t41 截图 `86`）后重建：新校验和（mac `3f9a088a…` 72,353,556 B / pc `41991a4c…` 78,183,444 B）、试读 28 场景（至 4-03、第四幕章卡「4-01 ～ 4-03（试读）」）、42 条用例 / 69 断言 / 87 截图、lint 2,771 dialogue blocks（86,110 字符）/ 85 menus / 5 images / 42 screens、asset-manifest v0.21（129 项） |
| v1.18 | 2026-12-20 | D-069 第四幕 4-04《工作台》接入（约 4,235 汉字 / 11 knots / 23 选项行；C 线 C-3 ①「我想接。一周来三天行吗？」需 `place>=1 or exposure_C>=2` → `flag_c3_took=true`、`place+1` clamp 2 / ②「我想想。」③「我不行。」零变化不惩罚；门槛不达标原位收缩；6 微选项 + 手记 3 组 + `note_self`；非 C 线 `n_arrive`/`n_back` 零变量）+ AI 素材扩充包（`image_gen` 10 静帧；`ffmpeg` 静帧微动 6 段 5 s WebM；`text_to_music` BGM-B；4 环境循环；2 SFX；7 条 AI 合成语音 + `voice_ai` 通道 + SET-22 独立开关；修 3-01 雨声切换；4-02 许野语音改按台词原文回调）+ t42～t45 后重建：新校验和（mac `23fe30b7…` 102,740,752 B / pc `ac72fa4b…` 108,571,640 B）、试读 29 场景（至 4-04、第四幕章卡「4-01 ～ 4-04（试读）」）、46 条用例 / 411 条 `assert` / 92 截图、lint 2,881 dialogue blocks（90,515 字符）/ 96 menus / 15 images / 42 screens、asset-manifest v0.22（169 项通过，NA-126～NA-165）；mac 包实机解压启动 10 秒存活、无 traceback |
| v1.19 | 2026-12-20 | D-070 UI/UX 纸面主题优化 + D-071 第四幕 4-05《接住 / 没有发生》接入（7,975 汉字 / 17 knots / 59 choices；E-0 入口路由 A/B/C 接住版 + A/B/C X 版；`flag_a3_open` / `flag_b2_pact` / `flag_e0_happened` / `e0_tail` 27 → 31 变量）+ AI 素材扩充包 v2（BG-10 公交站静帧 + 微动 WebM、3 条核心语音、雨伞 SFX）后重建：新校验和（mac `ded37438…` 105,873,064 B / 1,727 entries；pc `6fb51638…` 111,700,932 B / 1,743 entries）；试读 30 场景；全量 52 用例 / 508 断言 / 108 截图 PASS；lint 3,099 dialogue blocks（98,769 字符）/ 122 menus / 16 images / 42 screens；asset-manifest v0.23（NA-166～NA-178，verify_assets 182 项）；mac 实机解压启动约 85 秒 `ALIVE=1` 无 traceback |
| v1.20 | 2026-12-20 | D-072 第四幕收束：4-06《泥线》/ 4-07《后来的事》（七结局）/ 4-08《水位》（片尾）接入（试读 33 场景，全库 94,361 汉字；`ending_id` / `ending_tail`，31 → 33 变量）+ 七结局卡（无评分词）+ 结束屏「求助资源」+ PB-10 快捷栏一键静音 + BG-11 秋日水尺静帧 / 微动 WebM + BGM-C 程序化双分层 L1/L2（双通道，仅 L2 缓降）+ 3 条结局语音后重建：新校验和（mac `26f5a56c…` 110,814,708 B / 1,743 entries；pc `9cb20c75…` 116,643,522 B / 1,759 entries，`testzip()` 均 `None`）；全量 **63 用例 / 121 截图**（新增 t52～t62 与 `105`～`117`）；lint 3,378 dialogue blocks / 3,577 words / 108,872 characters / 143 menus / 17 images / 43 screens；asset-manifest v0.24（NA-179～NA-197，verify_assets 201 项）；Mac 实机 85 s `ALIVE=1` 无 traceback / errors；PC 未实机 |
| v1.21 | 2026-12-20 | D-074 内部打磨：4-08《水位》补写 7 结局 + E-0 三尾收束回响（858 → 1,337 汉字；全库 94,840；第四幕 35,773）+ E-0 结局卡三尾台词 + 快捷栏双组分隔 / 统一 19 px / 触屏中文化并补静音 + 历史屏自适应高度与阅读字号 / 字体 / 行距联动 + 结局卡「继续」加宽（`xminimum 280`）+ t60 强化 / t63 / 常驻走查工具（4-08 72 路径）后重建：新校验和（mac `4855cf17…` 110,826,018 B / 1,744 entries；pc `fa049a66…` 116,657,294 B / 1,760 entries，`testzip()` 返回 `None`）；mac 实机解压启动约 55 秒 `ALIVE=1`、无 traceback / errors / log.txt；mac 包内确认含新 `screens.rpy`（`quick_menu_right`）、`reading_flow.rpy`（`LW_ENDING_E0_TAIL_LINES`）与 `a4_08`（新「扣子放筐里」句）；不含 `testcases` 与 `tests/`；PC 包未在 Windows / Linux 实机（PB-12 保留）；未送审 / 未发布试玩 / 未替换 AI 素材 |
| v1.22 | 2026-12-20 | D-075～D-078 设计重做合并 main：暗水面界面 / 统一调色 / 混音表 / 四幕假选项 THIN 0（D-075 基线 99 处累计清零 99）/ 格言扫描 / 4-08 九支平铺收束（全库 101,844 汉字）；新校验和（mac `8274272d…` 116,431,881 B `ALIVE=1` / pc `24a94167…` 122,261,408 B）；64/64 用例、lint 3,635 blocks、verify_assets 204 项（manifest v0.29） |
| v1.23 | 2026-12-20 | D-079 v1.22 观感走查修复：此刻便签（纸面）内 6 个按钮改记录层纸底墨字样式（修 D-075 遗留对比度 bug）、右上「此刻」入口改深色底 + 浅水色字、输入框底框 + 纸面滚动条 + 175% 视口 350；t23 增对比度断言；主菜单副标决定保留；新校验和（mac `bf47decb…` 116,436,178 B / 1,743 entries，启动约 2 分钟存活无 traceback；pc `0dc17119…` 122,264,515 B / 1,759 entries）；64/64 用例、lint EXIT=0（3,635 blocks）、verify_assets 204 项（manifest v0.30） |
| v1.24 | 2026-12-20 | D-080 全场景背景补齐 + 应用图标替换：15 张 AI 背景 + 9 段 5 s 静帧微动 WebM + 新应用图标（`window_icon.png` / `icon.icns` / `icon.ico`）；`LW_VISUAL_BG` 33/33 + `s_1_03` / `s_cw02`，不再有 `bg paper` 场景底；t37 重写 + t45 / t46 过期断言修正；新校验和（mac `f97deb6d…` 165,632,195 B / 1,767 entries，启动存活 >30 s 无 traceback；pc `9e6ea06a…` 170,634,952 B / 1,783 entries）；64/64 用例、lint EXIT=0（32 images）、verify_assets 232 项（manifest v0.31） |
| v1.25 | 2026-12-20 | D-081 全量素材缺口补齐 + 能接尽接：6 张 AI 立绘（老吴 + 3 主角表情变体）+ 9 段 5 s 静帧微动 WebM（27/27 背景 image 全 `Movie`）+ 6 环境循环 + 10 SFX + 14 语音（退役 `v_lin_a206_now`）；立绘按节点 + 文本 cue 触发、环境 35/35 场景；新增 t65，t42 / t43 / t54～t57 断言适配；新校验和（mac `48c3008b…` 179,567,064 B / 1,811 entries，启动存活 28 s 无 traceback；pc `fe57c4a2…` 184,566,606 B / 1,827 entries）；65/65 用例、lint EXIT=0（38 images）、verify_assets 276 项（manifest v0.32） |
| v1.26 | 2026-12-21 | D-082 素材打磨第二轮：老吴第二表情立绘 `ch_laowu_soft` + 5 条高光语音（语音 31 条 / 立绘 11 张）+ 逐句表情 cue（4 → 28）+ `amb2` 第二层环境叠层通道 + t66 自检（截图 128～134）；全量 66 用例通过、manifest v0.33 282 项；新校验和（mac `98fb3ca2…` 181,399,936 B / pc `4648d09f…` 186,401,276 B） |
| v1.27 | 2026-12-21 | D-083 素材打磨第三轮 + Android APK 构建接入：老吴 `ch_laowu_stern` / `ch_laowu_tired` + 6 条高光语音（语音 37 条 / 立绘 13 张）+ 3 条第二层环境循环（音频草稿 31 条）+ 逐句表情 cue（28 → 86）+ 6 条语音 cue（26 → 32）+ t67 自检（截图 135～145）、t47 适配；`android.json` + 自适应图标 + 首个 APK（`com.apertureprism.lowwater-0.1-release.apk` 201,835,939 B `070ad4b7…`，v1+v2+v3 签名通过，minSdk 23 / targetSdk 36）；全量 67 用例通过、manifest v0.34 296 项；新校验和（mac `3278a6ed…` 188,161,924 B / pc `e8052151…` 193,162,111 B） |
| v1.28 | 2026-12-21 | D-084 修复主菜单入口（「开始」直接进入完整四幕；旧 1-03 + CW-02 最小原型移至 `lw_proto_start` 仅测试用；主菜单删「试读正式剧本」；结束屏改「这一遍读完了」）+ 素材打磨第四轮（5 条高光语音，语音 42 条 / `LW_VOICE_TEXT_CUES` 37 条；`amb2` 叠层 8 场景 + 58 键）+ t68 / t69 自检、t01–t15 适配；全量 69/69 通过、lint EXIT=0、manifest v0.35 302 项；新校验和（mac `8bb62540…` 188,450,142 B / 1,833 entries；pc `ee236009…` 193,450,413 B / 1,849 entries；APK `d245706c…` 202,156,543 B / 553 entries，42 语音） |
| v1.29 | 2026-12-21 | D-085 素材打磨第五轮：逐句表情 cue 86 → 127（+41）；`amb2` 叠层 9 场景 / 68 节点键；6 条高光语音（语音 48 条 / `LW_VOICE_TEXT_CUES` 43 条 / `LW_AUDIO_MIX_DB` 79）；新增 t70，t66 / t67 / t69 计数适配；lint EXIT=0、全量 70/70 PASSED、manifest v0.36 308 项；发行包 v1.29（mac `320b9f38…` 189,021,781 B / 1,839 entries；pc `f172efde…` 194,022,414 B / 1,855 entries；APK `bd1038e3…` 202,806,519 B / 559 entries，48 语音） |
| v1.30 | 2026-12-21 | D-086 素材打磨第六轮：逐句表情 cue 127 → 139（+12，1-02 / 1-04 / 1-05 / 2-02 / 2-04）；`amb2` 叠层 9 场景 / 81 节点键（+13）；6 条第四幕高光语音（语音 54 条 / `LW_VOICE_TEXT_CUES` 49 条 / `LW_AUDIO_MIX_DB` 85）；章节卡副标去「（试读）」；新增 t71，t67 / t68 / t70 计数适配；lint EXIT=0、全量 71/71 PASSED、manifest v0.37 314 项；发行包 v1.30（mac `8b617006…` 189,491,812 B / pc `af559744…` 194,491,683 B / APK `cb11fdf1…` 203,334,257 B，54 语音） |
| v1.31 | 2026-12-21 | D-087 素材打磨第七轮：逐句表情 cue 139 → 153（+14，3-01 / 3-02 / 3-05 / 3-08）；`amb2` 叠层 15 场景 / 96 节点键（+15）；6 条第一二幕高光语音（语音 60 条 / `LW_VOICE_TEXT_CUES` 55 条 / `LW_AUDIO_MIX_DB` 91）；新增 t72，t65 / t68 / t70 / t71 计数适配；lint EXIT=0、全量 72/72 PASSED、manifest v0.38 320 项；发行包 v1.31（mac `c1846fb4…` 190,206,937 B / pc `d46624e0…` 195,206,799 B / APK `7e603f6c…` 204,125,386 B，60 语音） |
| v1.32 | 2026-12-21 | D-088 素材打磨第八轮：6 张专属背景 + 6 段微动（背景 26 → 32 / WebM 27 → 33，场景背景去重 17 → 22 种）+ 3 张新立绘表情（立绘 13 → 16，`LW_VISUAL_TEXT_CUES` 153 → 162）+ 6 条语音（语音 60 → 66，`LW_VOICE_TEXT_CUES` 55 → 61 / `LW_AUDIO_MIX_DB` 91 → 97）；新增 t73（截图 152～158），t31 / t37 / t53 / t65 / t68 / t70 同步；lint EXIT=0、全量 73/73 PASSED、manifest v0.39 341 项；发行包 v1.32（mac `7400c2bb…` 216,081,431 B / pc `45a257ae…` 221,082,786 B / APK `0e957c7f…` 230,076,922 B，66 语音） |
| v1.33 | 2026-12-21 | D-089 素材打磨第九轮：6 张专属背景 + 6 段微动（背景 32 → 38 / WebM 33 → 39，场景背景去重 22 → 26 种）+ 2 张新立绘表情（立绘 16 → 18，`LW_VISUAL_TEXT_CUES` 162 → 172）+ 6 条语音（语音 66 → 72，`LW_VOICE_TEXT_CUES` 61 → 67 / `LW_AUDIO_MIX_DB` 97 → 103）；新增 t74（截图 159～166），t31 / t37 / t52 / t60 / t66 同步；lint EXIT=0（58 images）、全量 74/74 PASSED、manifest v0.40 361 项；发行包 v1.33（mac `c3c53804…` 239,714,484 B / pc `9c874b8a…` 244,712,762 B / APK `bbc6b856…` 253,778,641 B，72 语音） |
| v1.34 | 2026-12-22 | D-090 素材打磨第十轮：最后 6 张专属背景 + 6 段微动（背景 38 → 44 / WebM 39 → 45 / image 定义 39 → 45，运行时引用背景 43 种）+ 17 条新表情 cue（`LW_VISUAL_TEXT_CUES` 172 → 189）+ 6 条语音（语音 72 → 78，`LW_VOICE_TEXT_CUES` 67 → 73 / `LW_AUDIO_MIX_DB` 103 → 109）；新增 t75（截图 167～174），全局计数与 12 行旧背景断言同步；lint EXIT=0（64 images）、全量 75/75 PASSED、manifest v0.41 379 项；发行包 v1.34（mac `57f38210…` 266,006,145 B / pc `9aad67ab…` 271,002,596 B / APK `ad706af7…` 280,130,992 B，78 语音） |
