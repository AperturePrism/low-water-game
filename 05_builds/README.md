# 05_builds · 构建产物与运行说明

版本：`v1.16`（`0.1.0-prototype`；Phase 7 最小可玩循环原型 + Phase 7.1 加固 + Phase 7.2 交互接入「试读正式剧本」，含第一幕～第三幕 3-09 收官 + 第四幕 4-01《木牌》/ 4-02《十点前》；**D-067 4-02《十点前》落地**（4,354 汉字 / 14 knots / 19 choices；`main_line == "B"` 完整展开：3 主选项 ①「每天十点前发个‘在’字。我去不了也说一声。」→ `place+1` clamp 2、②「我可能记不住。」③「一路顺风。」→ 无变化；6 微选项 + 手记 3 组 + `note_self` + `flag_sank` 变体，仅 CW-01；A / C / 空 为简略背景场景：无主选项、零变量、2 微选项 + 手记 3 组）并接入试读（27 场景、第四幕章卡「4-01 ～ 4-02（试读）」），新增 t38 / t39；D-063～D-066：音频 R1（NA-94 / NA-95 重写）、4-01《木牌》落地与接入、设置页 AI 标注改 D-060 全 AI 口径、全素材二次接入（BG-08a / 沈青立绘扩用；视频 NA-119 WebM 接入 3-01；3-01 急雨段雨声）保留）｜生成日期：2026-12-20｜对应 `main`：D-067 收尾提交（见 `git log`）

> `05_builds/dist/` 下的 zip 为构建产物，按 `.gitignore` **不入 Git**（仅保留本 README / `.gitkeep`）。换机后按下方“重新构建”一条命令可复现。

## 1. 已有产物（`05_builds/dist/`）

| 文件 | 大小（bytes） | SHA-256 | 说明 |
|---|---|---|---|
| `low-water-0.1.0-prototype-mac.zip` | 72,353,556 | `3f9a088a60841b1b6b382f13075330e63fe929284efcf17e0928d4fbded66803` | macOS 应用包 `low-water.app`（显示名「低水位」，未签名、未公证；v1.17 已实机解压启动验证 10 秒存活、无 traceback / errors；含 4-01 / 4-02 / 4-03 / 视频 NA-119 / R1 音频与 `game/images` 3 张 AI 临时素材） |
| `low-water-0.1.0-prototype-pc.zip` | 78,183,444 | `41991a4cbaed7fe1ab1627d7a0cfa67868f8b74367b73ab0efd7e2f906004706` | PC 包：Windows（`low-water.exe`）+ Linux（`low-water.sh`）；含 4-01 / 4-02 / 4-03 / 视频 NA-119 / R1 音频与同批 `game/images/` 3 张 AI 临时素材 |

校验命令（macOS）：

```bash
cd 05_builds/dist
shasum -a 256 low-water-0.1.0-prototype-*.zip
```

两个包均通过 Python `zipfile.testzip()` 完整性检查（mac 1,684 条目 / pc 1,700 条目），均含 `game/ink_generated/a4_03.rpy(c)`、`game/ink_generated/a4_02.rpy(c)`、`game/ink_generated/a4_01.rpy(c)`、`game/video/bg01_gauge_morning_loop.webm`、`game/audio/drafts/` 2 条 MP3 与 BG-08a，且已排除项目 `game/testcases.rpy(c)` 与项目 `tests/` 目录（仅 SDK 依赖自带的 certifi / future 测试文件随包；测试与验收截图不随发行包分发）。

## 2. 运行方式

**macOS**
1. 解压 `low-water-0.1.0-prototype-mac.zip`，得到 `low-water.app`。
2. 双击运行。因包未签名/未公证，若系统提示“无法验证开发者”，请右键 `low-water.app` →「打开」→ 再点「打开」（或终端执行 `xattr -dr com.apple.quarantine low-water.app`）。
3. 首次进入：主菜单「开始」→ 开场总警告（可看完整清单）→「按推荐设置开始 / 我准备好了，开始」→ 1-03 提示卡 → 正文。
4. 试读正式剧本：主菜单「试读正式剧本」→ 章节卡（第一幕 1-01～1-08 / 第二幕 2-01～2-09 / 第三幕 3-01～3-09 与第四幕 4-01～4-03，共 28 场景，可按序或任选）→ 逐场试读；涉及 CW 场景先出提示卡（CW-07 2-07 首现，3-03 四天同走 CW-07 模板 A、可跳过只看摘要；3-02 占线走 CW-04 三档；3-04 关着的门、3-05 巡堤、3-06 水退了、3-07 空白的表仅 CW-01 基本质地，直接播放；4-03 一床被单走 CW-04 三档（D-068）；3-04 / 3-05 / 3-06 / 3-07 已接入 D-045 / D-051 / D-053 / D-054 新密度：手记词条 + 玩家自述 + 不改变量的微选项；3-05 为 6 处微选项 + 主选项 2 个可选（“好”只作硬编码收缩旁白）+ `note_self` 四选一引用；3-06 为 [S] 呼吸口：无主选项 / 无结算、6 处微选项零变量 + 手记 3 组 + `note_self` 四选一；3-07 为三主选项 + `accuracy_A` 判定 / 唯一 −1 例外 + 6 处微选项 + 手记 3 组 + `note_self` 四选一；3-08《坐在堤上的人》为 CW-02 模板 B：默认跳过并显示一句摘要「那一晚你在堤上坐了很久。后来有人来了。」，只有在「阅读与内容设置」里选“允许播放（仍会先询问）”后提示卡才出现“播放这段”；播放原文按当前权重分沈青 / 许野 / 林秀兰 / 老陈四变体，跳过与播放零变量差异；3-08 无选项，保持 `bg paper`；3-09《最低的一格》仅 CW-01 直接播放：4 个主选项（姐姐。/ 许野。/ 林师傅。/ 谁也没想到。）+ 6 处零变量微选项 + 手记 3 组，保持 `bg paper` 无立绘；3-09 之后出第四幕章卡「第四幕　学会在低水位里站立」「4-01 ～ 4-03（试读）」→ 4-01《木牌》进店 `inside` 后显示 BG-08a；随后进入 4-02《十点前》（仅 CW-01 直接播放：`main_line == "B"` 完整展开——3 主选项 + 6 微选项 + 手记 3 组 + `note_self`；其余主线为简略背景场景——无主选项、2 微选项 + 手记 3 组；4-02 保持 `bg paper` 无立绘）；再进入 4-03《一床被单》（CW-01 + CW-04 三档：`main_line == "A"` 完整展开——3 主选项 + 6 微选项 + 手记 3 组 + `note_self`，① 开门后显示沈青立绘 worried → warm、② worried、③ 不开门不显示立绘；其余主线为简略背景场景——无主选项、零变量、3 微选项 + 手记 3 组，n_door 显示 worried；背景保持 `bg paper`）。进入试读场景自动播放 BGM 草稿（NA-94），雨景 2-03 / 3-03 与 3-01 傍晚急雨段（`rain_and_umbrella` 起播、下一场景停止）叠加雨声草稿（NA-95）；可在设置「画面与声音」→「音频草稿（AI 生成 · 临时资产）」关闭（D-057 默认保留开启，可随时关）。**AI 生成临时素材（D-056 接入，D-060 全 AI 口径，D-066 扩用）**：BG-08a 秀兰裁缝铺·内（开门）显示于 1-05《下周三》、2-02《改裤脚》、2-06《灰线》、2-09 去裁缝铺分支 `w_c`、4-01《木牌》进店后，其余场景（含 3-04 关着门的铺子）保持 `bg paper`；沈青立绘显示于 1-06《周日的饭》（warm → worried → worried → warm → 离场）、2-05《家宴》（warm → worried → warm → 离场）、2-08《提前的勾》（worried → 离场）、2-09 去姐姐家分支 `w_a`（warm → 离场）、3-07《空白的表》（午饭 warm → 问“你是不是一直在骗姐” worried → 尾段 warm → 离场）；4-03《一床被单》（A 线 `c_yes` worried → `c_yes_talk` warm → `tail` 隐藏、`c_deflect` worried → `tail` 隐藏、`c_closed` 不开门不显示立绘；非 A 线 `n_door` worried → `n_back` 隐藏）；3-01《涨水》`levee_morning` 段显示微动背景视频 NA-119（`bg_gauge_morning`，WebM/VP9 5.06 s 静音循环，`library_arrive` 回 `bg paper`）；其余场景保持 `bg paper`。设置页底部说明：“本试玩版美术与音频均为 AI 生成（demo 临时资产）；后续打磨逐步替换。”（D-065）。

**Windows**
1. 解压 `low-water-0.1.0-prototype-pc.zip` 到任意目录。
2. 双击 `low-water.exe`（位于 `low-water-0.1.0-prototype-pc/`）。

**Linux**
1. 解压 `low-water-0.1.0-prototype-pc.zip`。
2. 在 `low-water-0.1.0-prototype-pc/` 下执行 `./low-water.sh`（如无权限先 `chmod +x low-water.sh`）。

**操作速查**
- 鼠标左键 / 空格 / 回车：推进对话；点击选项按钮做选择。
- 底部快捷栏（从左到右）：我现在需要离开 · 阅读与内容设置 · 回退 · 历史 · 快进 · 自动 · 存档 · 快存 · 快读。
- 「此刻」手记（D-045 / D-048）：右上角折角便签「此刻」，点击 / `H` / 手柄 Y 打开；词条整组变化时自动浮出旧词条（划线）+ 新词条 1.6 秒（可在「阅读与内容设置 → 「此刻」手记自动翻开」关闭）。便签底部「我现在……」可点三词卡（还撑得住 / 说不清 / 不太行）、自由写 ≤12 字或留空；不显示任何数字、进度、图标或提示音。`H` 原“隐藏对话框”改由鼠标右键等其它绑定承担。
- 主菜单：开始 / 读取存档 / 设置 / 阅读与内容设置 / 求助资源 / 退出。
- `Esc`：打开游戏菜单（首位为「我现在需要离开」）。
- `F9`：开发态调试面板（仅源码 `renpy.sh` 运行时 `config.developer` 为真可见；发行包中不显示）。
- 原型内容：1-03《九点四十》示例场景 + CW-02 默认跳过占位段（非正式剧情，仅演示内容警告与跳过机制）+ 设置最小集（字号 100/125/150/175%、行距、黑体/宋体、文字速度、自动推进、跳过已读开关、减少动效、主音量/音乐/音效、CW-02/CW-04 跳过策略、场景前提示卡开关、提示卡 15 秒超时自动跳过、「此刻手记」自动翻开（SET-20）、音频草稿（AI 生成 · 临时资产，SET-21）、求助资源页——已填入 2026-12-19 核实的 12356 等条目，见 `06_reference/crisis-resources.md`）。试读正式剧本共 27 场景（第一幕 1-01、1-02、1-04～1-08，第二幕 2-01～2-09，第三幕 3-01～3-09，第四幕 4-01～4-02）。无最终音频 / 最终美术：主体为纯色纸面底 + 思源黑体/宋体，仅 3 张 AI 临时美术（BG-08a、沈青 warm / worried）、1 条 AI 微动视频草稿（NA-119 WebM）与 2 条 AI 音频草稿占位（NA-94 / NA-95，R1 处理版）。

## 3. 重新构建

工作目录：仓库根 `low-water-game/`；SDK：`~/Applications/renpy-8.6.2-sdk/`（Ren'Py 8.6.2）。

```bash
# 1) 重建 ink 生成物（ink → inkjs JSON → Ren'Py .rpy）
node 04_engine/tools/ink_build.mjs

# 2) 资产 hash 校验（应为：校验通过 129 项、失败 0，manifest v0.21）
python3 04_engine/tools/verify_assets.py

# 3) lint（应为 0 error）
~/Applications/renpy-8.6.2-sdk/renpy.sh "$PWD/04_engine/renpy/low-water" lint

# 4) 构建 macOS 包 与 PC 包（Windows + Linux）
~/Applications/renpy-8.6.2-sdk/renpy.sh ~/Applications/renpy-8.6.2-sdk/launcher distribute "$PWD/04_engine/renpy/low-water" --package mac --destination "$PWD/05_builds/dist" --no-update
~/Applications/renpy-8.6.2-sdk/renpy.sh ~/Applications/renpy-8.6.2-sdk/launcher distribute "$PWD/04_engine/renpy/low-water" --package pc  --destination "$PWD/05_builds/dist" --no-update
```

自动化验收（42 条用例，截图输出到 `04_engine/renpy/low-water/tests/screenshots/`；重跑前先清空该目录）：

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
         lw_t99_reset_defaults; do
  ~/Applications/renpy-8.6.2-sdk/renpy.sh "$PWD/04_engine/renpy/low-water" test "$t" | tail -1
done
```

> 注意：重跑带截图用例前请先清空 `04_engine/renpy/low-water/tests/screenshots/`（同名截图会做像素比对）；`lw_t99_reset_defaults` 必须最后执行，把本机存档目录中的 persistent 设置恢复默认。

## 4. 验收结果摘要

- PB-01 ~ PB-12：**通过 10 项**；**部分通过 2 项**（PB-10 离开屏无单独一键静音、当前用设置页主音量条，资源页已核实填入；PB-12 已补 macOS 发行包解压后实机启动验证（D-050 / D-051，两次均进入主菜单、无 `traceback.txt`），但 app 仍未签名、Windows / Linux 未做双击实机记录）。逐项证据见 `00_docs/phase7-report.md` v1.1 与 `07_playtest/bug-log.md` BUG-001。
- 自动化用例：42 条（t01~t36 + t37 + t38 + t39 + t40 + t41 + t99）全部 PASSED（0 失败），69 条断言，87 张验收截图（清空 `tests/screenshots/` 后全量重跑实测：含 t23 的手记 / 微选项 5 张，t24 / t25 的 3-05 `57`～`60` 4 张，t26 的 3-06 `61`～`63` 3 张，t27–t29 的 3-07 `64`～`68` 5 张，t31 的 2-02 背景 / 3-07 沈青立绘 `69`～`71` 3 张，t32 / t33 的 3-08 默认跳过与允许播放 `72`～`75` 4 张，t34 的 3-09 主选项与微选项 `76` / `77` 2 张，t36 的 4-01 主选项 `78`，t37 的全素材接入 `79`～`82` 4 张，t38 的 4-02 B 线主选项 `83`，t39 的 4-02 非 B 简略背景 `84`，t40 的 4-03 A 线主选项 `85`，t41 的 4-03 非 A 简略背景（含沈青 worried 立绘）`86`；设置页 `15`–`20` 因 AI 标注 D-060 新文案重建基线，`57` 因便签打开等待调整重建基线；t27–t29 直接调用 ink label 仍为纸面底，不受立绘影响）。
- `renpy lint`：通过（2,771 dialogue blocks（86,110 字符）/ 85 menus / 5 images / 42 screens，0 error）。
- `routes.py`：ink 叶子路径与 `ink_paths.mjs` 覆盖全库 30 个 ink 文件（4-01 默认态 128 路径 / 2 终态；4-02 默认态（非 B）4 路径 / 1 终态；4-03 默认态（非 A）8 路径 / 1 终态）；r1–r5 代表路径终态与 Ren'Py 实测一致。3-09 专项走查另覆盖 50,064 组前置 × 3 断言 = 150,192 PASS（4 终态 × 64 组权重 / 暴露 / `w1_pick` 组合）；4-01 专项矩阵走查 12,288 runs / 159,744 断言 0 失败（`main_line` A/B/C/空 × `place` 0/1/2 × `maintenance` 2/4 × `note_self` 四值 × 主选项 2 × 64 微选项组合）；4-02 专项矩阵走查 9,288 runs / 124,848 断言 0 失败（B 线：`place` 0/1/2 × `maintenance` 2/4 × `flag_sank` 2 × `note_self` 4 × 192 路径 = 9,216；非 B 线：`main_line` A/C/空 × `place` 0/1/2 × `flag_sank` 2 × 4 路径 = 72）；4-03 专项矩阵走查 18,624 runs / 277,248 断言 0 失败（A 线：`maintenance` 2/4 × `exposure_A` 0/1/2/3 × `accuracy_A` 0/1/2 × `note_self` 4 × 192 路径 = 18,432；非 A 线：`main_line` B/C/空 × `maintenance` 2/5 × `exposure_A` 0/3 × `accuracy_A` 0/2 × 8 路径 = 192）。
- `verify_assets.py`：校验通过 129 项、失败 0（见 `00_docs/asset-manifest.md` v0.21；含 NA-123～NA-125 的 4-03 ink 27,248 B / JSON 27,761 B / `a4_03.rpy` 23,827 B、NA-120～NA-122 的 4-02 ink / JSON / `a4_02.rpy`、NA-114～NA-116 的 4-01 ink / JSON / `a4_01.rpy`、NA-117 / NA-118 的 `audio_pipeline.py` / `r1_report.json`、NA-119 WebM、NA-94 / NA-95 R1 新文件、NA-99 `scene_visuals.rpy` 7,188 B、NA-10 `sources.json` 22,967 B）。
- 构建环境：Ren'Py 8.6.2.26112614，macOS，本机外部 SDK `~/Applications/renpy-8.6.2-sdk/`。

## 5. 已知限制与待确认项

1. macOS 包**未签名、未公证**，`CFBundleIdentifier` 仍为模板默认 `com.domain.game`（正式发试玩包前应改为 `com.lowwater.game` 并处理签名）。
2. macOS 解压后的 `.app` 已实机启动验证通过（D-050 修 `guisupport.rpy` 的 `gui7` 导入后、D-051 接入 3-05 后、D-053 接入 3-06 后、D-054 / D-055 后的 v1.11、D-056 后的 v1.12、D-059 后的 v1.13、D-062 后的 v1.14、D-063～D-066 后的 v1.15、D-067 后的 v1.16、D-068 后的 v1.17 最终包，均进入主菜单且无 `traceback.txt`）；Windows / Linux 包尚未实机双击启动。
3. 未构建 Android / iOS / Web。
4. 无最终音频 / 美术资产：`LW_AUDIO_AVAILABLE = False`；仅接入 AI 音频草稿占位（NA-94 `bgm_dike_a_draft.mp3` 经 D-063 R1 重写为 59.400 s / −20.3 LUFS / 真峰值 −3.4 dBFS / 1,127,817 B，NA-95 `amb_rain_draft.mp3` 为 14.873 s ×9 = 133.857 s / −22.3 LUFS / 真峰值 −3.1 dBFS / 2,428,262 B，位于 `game/audio/drafts/`；D-057 默认保留，SET-21 默认开、可关闭；BGM 仍单轨占位，`maintenance` 缓降作用于整轨为近似；接缝检查为采样级，MP3 播放器层循环接缝待人工试听复核）；美术为 **AI 生成 · demo 临时资产 · 后续打磨逐步替换（D-056 接入，D-060 口径，D-066 扩用）**：BG-08a（1-05 / 2-02 / 2-06 / 2-09 `w_c` / 4-01 `inside`）、沈青 warm / worried（1-06 / 2-05 / 2-08 / 2-09 `w_a` / 3-07）、视频 NA-119（3-01 `levee_morning`），其余场景仍为纯色纸面 UI + 开源字体；已知缺陷（worried 原图轻微遮罩接缝、BG 3.04 MB 超 2 MB 目标、PSD 近似分层）留待后续打磨逐步替换。按 D-060，demo 与可预见首版不设人工画师 / 配音 / 混音；音频替换路线见 `03_audio/audio-replacement-research.md` v1.1（D-061 调研；D-063 R1 已完成（峰值 + 循环基础处理）；R2 分轨 / R3 Mirli 本机 spike 待做）。
5. 求助资源页已填入 2026-12-19 核实的热线条目（12356、北京市心理援助热线、希望24热线、12355、紧急 110/120；来源见 `06_reference/crisis-resources.md`，每次发版前复核）；分级 16+ 拟议未复核（V-06）；叙事顾问未引入（V-04）。
6. 设置面板仅为 `accessibility-spec.md` 的最小集合，不含 TTS、改键、文本历史字号/背景不透明度等。
7. 四个关键决策（D-101 ~ D-104）已于 2026-12-19 获用户追认（“按你计划执行”）。
8. 新密度（手记 + 微选项）目前覆盖 3-04～3-09 与 4-01 / 4-02 / 4-03 共 9 场（4-03：A 线 3 主选项 + 6 微选项零变量 + 手记 3 组 + `note_self` 四选一 + `accuracy_A>=2` / `maintenance>=4` 变体；非 A 线无主选项、零变量、3 微选项 + 手记 3 组；4-02：B 线 3 主选项 + 6 微选项零变量 + 手记 3 组 + `note_self` 四选一 + `flag_sank` 变体；非 B 线无主选项、2 微选项零变量 + 手记 3 组；3-07：三主选项 + `accuracy_A` 判定 / 唯一 −1 例外 + 6 处微选项零变量 + 手记 3 组 + `note_self` 四选一引用；3-08：CW-02 零变量；3-09：4 主选项 + 6 微选项 + 手记 3 组；4-01：2 主选项 + 6 微选项零变量 + 手记 3 组 + `note_self` 四选一）；试读其余 19 场尚未回补；手记无音效（有意为之），手柄 Y 与屏幕阅读器 TTS 尚未实机验证。
9. 3-05 / 3-06 / 3-07 / 3-09 / 4-01 / 4-02 / 4-03 的 `note_self` 引用目前仅在 Ren'Py 自动化（t24–t29 / t34 / t36 / t38 / t40）与 `lw_gate7.mjs` / `lw_gate8.mjs` / `lw_gate9.mjs` / 4-01 / 4-02 / 4-03 专项矩阵中验证，正式试玩中的实际观感待下一轮体验反馈；3-07 ③「我没有。」的 `accuracy_A−1` 已经用户 D-058 确认保留（列入待顾问确认 ㊷，后续如顾问认为有“扣分感”再评估）；3-08 / 3-09 / 4-01 / 4-02 列入**待叙事顾问审读**（V-04 未闭环）。
10. 画师子 Agent 交付包的 PSD 写入器在冻结时仍有结构校验问题（PSD 可能无法被严格解析器打开），且外部 PSD 分层为 AI 单图近似分层；外部 `/Users/coldbreeze/LowWaterAssets/phase-b/` 保留源文件（与仓库交付包清单存在 6 条不一致，不进 Git），留待后续打磨重建，不阻塞运行期试玩。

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
