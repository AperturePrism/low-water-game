# 《低水位》引擎规格（Engine Spec）

| 字段 | 内容 |
|---|---|
| 版本 | v0.14（2026-12-20：**D-074 内部打磨：快捷栏双组分隔 / 统一 19 px + 触屏中文化与静音；历史屏自适应高度 + 跟随阅读字号 / 字体 / 行距；结局卡 E-0 三尾台词 + 「继续」加宽；4-08 补全 7 结局 + E-0 三尾收束回响（1,337 汉字）；t60 强化 + t63 + 4-08 走查工具 72 路径**；v0.13：**D-072 第四幕收束 4-06～4-08 试读接入 + 七结局卡 + 结束屏「求助资源」+ PB-10 快捷栏一键静音**：`reading_flow.rpy` 33 场景（4-06《泥线》/ 4-07《后来的事》/ 4-08《水位》）；`LW_ENDING_CARDS` 7 项只显示「结局」+ 标题 + 一句台词 + 「继续」（无评分词）；结束屏「求助资源」按钮；`scene_visuals.rpy` 新增 `bg_dike_autumn`（BG-11 静帧 + 5 s WebM 微动）与 4-06～4-08 映射；`audio_layers.rpy` BGM-C 程序化双分层双通道（`bgm_l1` + `bgm_l2`）+ 4-06～4-08 场景 / label 环境 / 3 条结局语音 cue；`accessibility.rpy` `lw_all_muted` / `lw_toggle_all_mute` + `screens.rpy` 快捷栏静音按钮；v0.12：D-070 UI/UX 纸面主题 + D-071 4-05 接入） |（主菜单 / 标准菜单 / 确认框 / 选项 / 对话窗 / 快捷栏纸面化与中文化；`ui_styles.rpy` / `screens.rpy` / `gui.rpy`）+ **D-071 第四幕 4-05《接住 / 没有发生》试读接入**（`a4_05` 30 场景；E-0 入口路由；BG-10 微动循环 / 3 条核心语音 / 雨伞 SFX / 按 knot 环境切换）；v0.11：D-069 第四幕 4-04《工作台》试读接入 + AI 素材扩充包全接入 + 角色语音系统（`a4_04` 29 场景；C 线 C-3 ① 需 `place>=1 or exposure_C>=2` → `flag_c3_took=true`、`place+1` clamp 2、②③ 零变化；门槛不达标收缩；非 C 线简略背景零变量；`scene_visuals.rpy` 扩为 8 背景映射 + 6 段 `Movie` 微动循环 + 林秀兰 / 许野立绘；`audio_layers.rpy` 增 BGM-B / 4 环境 / 2 SFX / `voice_ai` 通道与 7 条语音 + 原文回调；`accessibility.rpy` 增 SET-22；修复 3-01 雨声切换）；全量 46 用例 / 411 条 `assert` / 92 张截图；lint 2,881 dialogue blocks（90,515 字符）/ 96 menus / 15 images / 42 screens；`verify_assets` 169 项（manifest v0.22）；v0.10 及之前增补保留） |
| 日期 | 2026-12-20 |
| 状态 | v0.1 为 Phase 6 冻结规格（“不含引擎代码”的约束在 Phase 6 阶段门内有效，已由用户确认进入 Phase 7 后解除）。当前 Phase 7.2 已按本规格建成 Ren'Py 8.6.2 工程（`04_engine/renpy/low-water/`），已接入 **33 场景**（第一幕 1-01～1-08 含 1-03 示例、第二幕 2-01～2-09、第三幕 3-01～3-09 收官、第四幕 4-01～4-08 全幕收束）、CW（含 3-08 的 `# cw-skip` 模板 B；3-09 / 4-01 / 4-02 仅 CW-01 直接播放；4-03 走 CW-04 三档）、无障碍、试读流程、D-045「此刻手记」、D-055 音频草稿（D-063 R1 重写）、D-056 临时首版背景/立绘与 **D-066 / D-068 全素材接入**（`scene_visuals.rpy`：BG-08a / 沈青立绘扩用至 1-06、2-05、2-08、2-09、3-07、4-03 + 视频 NA-119 `Movie` 背景；lint 5 images / 42 screens）；D-064 新增 t36（4-01 C 线重开 + 主选项 ①）、D-066 新增 t37（全素材接入）、D-067 新增 t38（4-02 B 线 ①，`place` 1→2）/ t39（4-02 非 B 线简略背景，零变量）、D-068 新增 t40（4-03 A 线 ①，`exposure_A` 1→2）/ t41（4-03 非 A 线简略背景 + n_door 立绘），全量 42 用例（t01–t41 + t99）/ 69 断言 / 87 截图；D-069 新增 t42（4-04 C 线 ①，`flag_c3_took=True` / `place` 1→2）/ t43（门槛失败选 ②，零变化）/ t44（非 C 线简略背景）/ t45（素材扩充包自检），全量 46 用例（t01–t45 + t99）/ 411 条 `assert` / 92 张截图；D-069 画面 / 音频 / 语音接入见 §6.4 增补与 §6.6；下文 §1–§5 保留原规格语义，§6.3 / §6.4 增补实际落地说明 |
| 关联 | `00_docs/mechanism-spec.md`、`00_docs/accessibility-spec.md`、`00_docs/content-warning-plan.md`、`00_docs/prototype-brief.md`、`00_docs/production-plan.md`、`00_docs/decision-log.md`（D-101、V-01、V-07） |

---

## 1. 设计目标与非目标

**目标**
1. 叙事优先：文本是默认形态；新增/修改一场戏只需改 `01_narrative/ink/` 并在一条命令内完成“编译 → 转换 → 校验”。
2. 引擎自带、开箱即用的视觉小说基础体验：存档/读档、回滚、文本历史、跳过已读、自动推进、文本速度与字号。
3. 机制不显示数值；三轴只通过 ink 条件（选项收缩、对话变体）与极缓的声音变化体现。
4. 分项内容警告、提示卡、跳过并显示摘要的完整实现，且跳过**不产生任何变量差异**。
5. 跨平台：Windows / macOS / Linux 首版；Android 视需要后补；iOS 不承诺。
6. 所有资产导入可校验（SHA-256）；构建可复现。

**非目标**
- 不做实时演出、场景探索、战斗、小游戏、配音系统（首版无配音）、在线功能、成就系统、云存档。
- 不内置“好感度 / 理智值任何形式的计量条 / 多结局收集册显示数值”。
- 不引入 articy:draft X（分支规模 34 场景 + 7 结局，文档 + ink 足够管理）。

---

## 2. 候选引擎对比矩阵

| 维度（权重） | Ren'Py 8.6.2（首选） | Godot 4.8 + Dialogic | 自建 Web / 桌面外壳 + inkjs |
|---|---|---|---|
| VN 基础体验：存档/读档/回滚/历史/跳过已读/自动（高） | **内置，成熟**（5） | 需插件 + 自建，回滚基本不可得（2） | 全部自建（1） |
| 文本与中文本地化支持（高） | 文本标签、字体、CJK 断行（待实测 V-07）（4） | 需自建文本排版（3） | 自建（2） |
| 无障碍（字号、文字速度、self-voicing 读屏）（高） | 内置文字速度/字号体系、self-voicing（待实测）（4） | 需自建（2） | 需自建（2） |
| ink 集成（高，V-01） | **非原生**：需“ink 子集转换器”或第三方 Python 运行时（见第 5 节）（2–3） | 有 inkgd / Dialogic 插件路线（4） | inkjs 原生运行时（5） |
| 内容警告/跳过系统的可实现性（中） | 用 `screen` + `label` 完全可控（5） | 可实现（4） | 可实现（4） |
| 授权/成本（中） | MIT 为主，免费商用（5） | MIT，免费商用（5） | 自建维护成本（4） |
| 跨平台打包（中） | 一条命令出 Win/mac/Linux（5） | 需导出配置（4） | 需分别打包（2） |
| 构建体积/性能（低） | 小、快（5） | 中（4） | 取决于外壳（3） |
| 学习成本（低） | 低，脚本化（5） | 中，需 GDScript/场景（3） | 高（1） |
| 风险 | V-01 集成是最大未知数 | 缺 VN QoL，工作量翻倍 | QoL 全自建，违背“叙事优先” |
| **加权结论** | **首选（需解决 V-01）** | 备选：仅当用户确认“确实需要 Ren'Py 之外的能力” | 不推荐（仅备选） |

> 规则（`project-charter.md` 11.2）：不得以“功能更多”为由推荐 Godot/Unity；若改选 Godot，须先回答“Ren'Py 哪里不够用”。目前唯一让 Godot 占优的维度是 **ink 原生运行时**——这正是 V-01 必须在 Phase 7 第 1 天用 spike 验证的原因；若 spike 失败且用户不接受转换器路线，再提请用户改选 Godot + inkgd（D-101 备选 B）。

---

## 3. 推荐方案：Ren'Py 8.6.2（本机已装 `~/Applications/renpy-8.6.2-sdk/`，`renpy.sh --version` = 8.6.2.26112614）

> 预装不构成选型结论；**D-101 待用户确认**。

---

## 4. 运行时架构（Ren'Py 方案）

```
01_narrative/ink/*.ink ──(inkjs compile)──► *.json
        │
        └─(tools/ink2renpy.mjs：受限子集转换)──► 04_engine/renpy/low-water/game/ink_generated/*.rpy  （生成物，不手改）
```

- **单一事实来源**：`01_narrative/ink/*.ink`。任何人不得在引擎工程里另行维护一份平行剧情文本；引擎里的 `ink_generated/*.rpy` 是**生成物**，在文件头写 `# GENERATED FROM <ink 路径> sha256=<hash> — 勿手改`，并纳入 `.gitignore`？→ 否：为可构建性允许提交生成物，但 CI/构建前会重新生成并比对；不一致即失败。
- **转换器职责**（`tools/ink2renpy.mjs`，Node，Phase 7 第 2 天交付）：
  - 只支持 **受限 ink 子集**（白名单，Phase 7.2 交互接入时按正式脚本扩展）：`VAR`、`= 赋值`、`knot`、`->` divert、`* [文本]` 选项（含缩进子块）、`* { 条件 } [文本]` 条件选项、选项文字内联条件 `{ 条件: A|B }`（生成两条互斥条件 menu 项）、`{ 条件: ... }` 块 + `- else:`、单行 `{ 条件: 文本 }`、gather（单独一行 `-`，无运行时效果）、逻辑行 `~`、`# tag`、`-> END`、`INCLUDE`（`ink_build.mjs` 预处理时按相对路径内联为纯文本，`VAR` 仍统一汇总到 `ink_vars.rpy`）。
  - **不启用**：`LIST`、tunnel、thread、函数调用、`EXTERNAL`、序列、state machine、随机（`~ RANDOM`）。这些若在 ink 中出现，转换器直接报错退出（`E_UNSUPPORTED`）。
  - 映射规则：`VAR x = v` → `default inkv_x = v`；`knot` → `label ink_<knot>:`；choice → `menu:`；条件的选项收缩在生成时变成 `if` 包裹的 menu 项（与 ink 语义一致）；`# cw:xx` / `# cw-skip` / `# cw-summary` / `# cw-end` → 生成对应 `call cw_gate("xx")` 等调用。
  - 转换产出可读的 `.rpy`，保留原 ink 行号注释便于排错。
- **备选路径（若 spike 发现不可行）**：评估社区 Python ink runtime（需核实维护状态、许可证、对 ink 版本的兼容——**未验证**，不在规格中做任何承诺）；仍不行 → 提请用户改选 Godot + inkgd（D-101 B）。

### V-01 spike（Phase 7 第 1 天，限时 0.5–1 天，在 `~/LowWaterSpike/` 临时目录做，不写 `04_engine/`）
1. 新建空 Ren'Py 工程，把 `01_narrative/ink/sample-scene.ink` 走“inkjs 编译 → 转换器 → .rpy”生成，运行能完整走完 1-03 三段选择；
2. 验证 5 条路径的终态变量与 `test-play.mjs` 一致（如实到底、全表演、中途如实、拒绝、答应）；
3. 验证 CJK 字体渲染、字号 100%/175%、文字速度、回滚、历史、存档读档；
4. 记录结果到 `decision-log.md`，结论：`V-01 = 通过（Ren'Py + ink2renpy）` 或 `失败 → 提请改选`。

---

## 5. 工程结构（Phase 7 确认后创建，本轮不创建）

```
04_engine/
├── tools/
│   ├── ink_build.mjs        # ink → json（调用 ~/Applications/inkjs 的 Compiler）→ ink2renpy → 生成 .rpy
│   ├── ink2renpy.mjs        # 受限子集转换器
│   ├── verify_assets.py     # 对照 00_docs/asset-manifest.md 校验导入文件 SHA-256
│   └── routes.py            # 自动遍历：按规则走所有选择 → 覆盖 7 结局 + 全部 CW 分支
└── renpy/
    └── low-water/
        ├── game/
        │   ├── script.rpy           # 入口：title → cw_intro → 第一幕入口 → ending_router
        │   ├── options.rpy          # 游戏名、版本、默认偏好、窗口/分辨率 1920×1080
        │   ├── gui.rpy / screens.rpy# 按 02_art/visual-direction.md 第 5 节定制
        │   ├── systems/
        │   │   ├── cw.rpy           # 开场总警告、逐项清单、提示卡、跳过并显示摘要、flag 记录
        │   │   ├── accessibility.rpy# SET-01~SET-20 映射、字号/行距/不透明度/减少动效、手记自动翻开
        │   │   ├── reading_flow.rpy # 试读入口/场景串联/开场重置（含 lw_note_reset）
        │   │   ├── note_card.rpy    # D-045「此刻手记」：折角便签入口、1.6 秒自动翻开、完整便签与玩家自述（新增）
        │   │   ├── audio_layers.rpy # BGM 三层叠加、maintenance 缓变规则、无缝环境循环
        │   │   ├── scene_visuals.rpy# D-056 场景画面：`lw_apply_scene_visual` / `lw_visual_on_label`（BG-08a 与沈青立绘，label_callbacks 注册；临时首版 AI 辅助美术）
        │   │   ├── ending_router.rpy# 调 ink 的 ending_router，映射到 7 个结局卡
        │   │   └── dev_panel.rpy    # F9 调试面板（仅开发版；release 构建自动禁用）
        │   ├── ink_generated/       # 生成物（按幕/场景分文件）
        │   ├── fonts/               # OFL 字体 + 授权文件
        │   ├── images/ audio/       # 来自 02_art/final、03_audio/final（导入时校验 hash）
        │   └── tts/                 # self-voicing（可选验证）
        ├── android.json / ios 配置（后置）
        └── build/                   # .gitignore 排除
```

**命名约定**：ink knot 小写下划线；场景编号 = 幕-序号（`act1_s03`）；变量名与 `mechanism-spec.md` 一致（`maintenance`、`exposure_A` 等；转换后加 `inkv_` 前缀，仅引擎内部用）。
**文件头生成标记**：`# GENERATED FROM 01_narrative/ink/xxx.ink sha256=...`。

---

## 6. 核心系统实现要点（Ren'Py 方案）

### 6.1 基础体验（内置，仅需设置默认值）
| 项 | 默认 | 说明 |
|---|---|---|
| 回滚 | 开启（Rollback） | 允许回退；不得因回退产生数值提示 |
| 跳过已读 | 默认**关**（SET-13） | `config.allow_skipping` 与 `preferences.skip_unseen = False` |
| 自动推进 | 关，可开 | 速度可调；遇选择停 |
| 文本历史 | 开启 | `_history_list` |
| 文本速度 | 中（≤ 40 字/秒），可调至“立即” | 默认不要太慢 |
| 存档 | 20 页 × 6 槽 + 快速存档 | 存档缩略图保留 |
| 跳过未读 | 禁用 | — |

### 6.2 内容警告与跳过系统（`systems/cw.rpy`）
- 入口：标题 → 开场总警告（`content-warning-plan.md` 第 5 节全文）→ 逐项清单（CW-01~CW-10，每项可勾“跳过此类”）→ 求助资源页（可选进入）→ 开始。
- 场景前提示卡：ink 场景头 `# cw:04` → 进入场景前调用 `cw_gate("04")`：显示提示卡 A（继续 / 跳过并看摘要 / 去设置）。选择“跳过” → 跳到 `# cw-summary` 与 `# cw-end` 之间的摘要文本 → 继续下一场景；**不修改任何叙事变量**（除 `flag_cwc02_played` 不计入结局路由）。
- CW-02（3-08）：默认跳过。开场清单中可主动选择“播放此场景”。播放与跳过的唯一差异：`flag_cwc02_played`（不参与结局路由）。
- 常驻入口：任意时刻 `Esc` → “我现在需要离开”（暂停/退出到标题/静音/资源页）。
- 超时自动跳过（C-05）：默认关；开启后提示卡全屏计时（低压力样式，无倒计时滴答声），超时自动走“跳过并看摘要”。

### 6.3 机制落地
- 三轴变量全部在 ink 内维护（`mechanism-spec.md` 第 1、2 节）；Ren'Py 不读取、不展示。（实现说明：`game/ink_generated/ink_vars.rpy` 默认 24 个 `inkv_` 变量；调试面板只在开发版可用。）
- **「此刻手记」（D-045 / D-048，`systems/note_card.rpy`）**：`config.interact_callbacks` 在每次交互后比对 `inkv_note_1..5` 签名；变化且设置 `lw_note_auto` 为开 → 右上角浮出旧词条（划线）+ 新词条 1.6 秒（`lw_reduce_motion` 开时不做淡入）；`lw_note_snapshot` 保存展示快照，不写回 ink 变量。常驻入口 `screen lw_note_overlay`（zorder 90，`quick_menu` 显示时出现）：右上折角便签「此刻」，点击 / `H` / 手柄 Y 打开 `screen lw_note_card`（modal zorder 240）。`H` 已从 `config.keymap["hide_windows"]` 的 `noshift_K_h` 解绑；`lw_reading_start` 调 `lw_note_reset()` 清空快照与自述缓冲。便签内容只有 `inkv_note_1..5` 的 5 行非空词条（≤12 字/行）与 `inkv_note_self`（玩家三词卡 / 自由写 ≤12 字 / 留空）；无数字、无条形、无颜色语义、无图标、无音效。
- **微选项**：仍是 ink 普通 choice，但遵守“分支内零 `~`、零判定、1–2 句汇合”；`ink2renpy` 无需特殊处理，测试用 `ink_gate6.mjs` 与 t23 断言保证零变量变化。
- 选项收缩：在 ink 中写条件 choice；`ink2renpy` 生成条件 menu。
- 隐藏反馈：对话变体、收缩旁白（`*（……的话，好像说不出来了）` 之类，按原文稿）。**无任何 UI 数字/进度条/图标**。
- 结局路由：ink 的 `ending_router` 返回结局 ID → `ending_router.rpy` 显示对应结局卡。
- 调试面板 F9（仅开发版）：显示 `maintenance / exposure_* / accuracy_* / weight_* / place / flags`，release 禁用（`config.developer` 判断）。

> v0.2 实现勘误（2026-12-19）：上条“Ren'Py 不读取三轴”指**不展示**——`audio_layers.rpy` 需读取 `inkv_maintenance` 做 BGM L2 缓变（若已接入音频）；手记读取的 `inkv_note_*` 不是三轴变量。
>
> **v0.7 实现增补（D-062，2026-12-19）·3-09《最低的一格》（W-2 · `main_line` 锁定）**：`globals.ink` 新增 `w1_pick`（第二幕 2-09 所选线 “A”/“B”/“C”，初值空）与 `main_line`（“A”/“B”/“C”，初值空），变量 24 → 26；`2-09-cicada.ink` 三处 W-1 分支分别写入 `w1_pick="A"/"B"/"C"`。`3-09-lowest-notch.ink` 主选项 ① 姐姐 `weight_A+2` / ② 许野 `weight_B+2` / ③ 林师傅 `weight_C+2`（各自 clamp 8）/ ④「谁也没想到。」三项均 +0；选 ①②③ 后在 `w_a/w_b/w_c/w_none` 中按 argmax 取 `main_line`，平局取 3-09 所选线，另一线严格更高取更高者；选 ④ 取 `w1_pick`；`w1_pick==""` 取权重最高，仍平局取 `exposure_*` 最高，再平局取 A；不改 `maintenance / exposure_* / accuracy_* / place / flag_*`。`ink_build.mjs` 登记 `a3_09`；`reading_flow.rpy` `LW_READING_SCENES` 增 `a3_09`（cw 01），`lw_reading_start` 在 3-08 后 `call lw_reading_play("a3_09", "3-09 最低的一格", ["01"], "", "")`，章卡 `3-01 ～ 3-09（试读）`、结束屏“共 25 个场景”；3-09 仅 CW-01，无提示卡，`bg paper` 无立绘。转换器修正：`ink2renpy.mjs` 的 `trExpr` 与 `ink_build.mjs` 的静态变量扫描跳过字符串字面量（修复 `"A"` 被误替换为 `"inkv_A"` 的隐患）；`ink_paths.mjs` 路径上限 200 → 600，终态快照输出 `w1_pick` / `main_line`。t34 / t35 覆盖两种 `main_line` 锁定分支（截图 `76` / `77`）；`ink` 层专项走查 50,064 组前置 × 3 断言 = 150,192 PASS。

> **v0.8 实现增补（D-064 / D-066，2026-12-20）·第四幕 4-01《木牌》+ 全素材二次接入**：`01_narrative/ink/act4/4-01-wooden-sign.ink`（4,044 汉字 / 11 knots / 128 路径 / 2 终态；`main_line` A/B/C/空 在 `shop_door` 切来意变体；主选项 2 项：① 留下分扣子 → `place+1` clamp 2，② 坐一会儿就走 → 无变化；6 处微选项零变量 + 手记 3 组 + `note_self` 仅在 `tail` 引用；仅 CW-01）。`ink_build.mjs` 登记 `a4_01`；`reading_flow.rpy` 增 `a4_01`、第四幕章卡 `第四幕　学会在低水位里站立`（`4-01（试读）`），结束时总文案“共 26 个场景（1-03 沿用示例场景）”“第四幕 4-02 ～ 4-08 尚未接入”。`scene_visuals.rpy`（NA-99）D-066 扩用：`LW_VISUAL_BG` 增 `a1_05`（BG-08a）；`lw_visual_on_label` 增 `a1_06`（`schedule_appears` warm → `a1_no` worried → `schedule_handed` worried → `after_lunch` warm → `scene_end` hide）、`a2_05`（`scene_start` warm → `b_no_unheard` worried → `tail` warm → `scene_end` hide）、`a2_08`（`saw_table` worried → `scene_end` hide）、`a2_09`（`w_a` warm / `w_c` → `bg_tailor_open`，`tail` hide + 回 `bg paper`）、`a3_01`（`levee_morning` → `bg_gauge_morning` = `Movie(play="video/bg01_gauge_morning_loop.webm", loop=True)`，`library_arrive` 回 `bg paper`）、`a4_01`（`inside` → `bg_tailor_open`）；原有 `a3_07` 立绘逻辑保留。视频 NA-119 为 NA-81 mp4 经 ffmpeg libvpx-vp9 去音轨转码（5.06 s / 1280×720 / 577,803 B；mp4/HEVC 在 Ren'Py 测试渲染下呈棋盘格，改用 WebM/VP9 后正常渲染）。`audio_layers.rpy` 增 `lw_audio_on_label` / `lw_audio_label_callback`（init 999 注册）：`ink_a3_01_rain_and_umbrella` 起播 `amb` 雨声（fadein 1.5 s），下一场景入口由 `lw_sync_scene_audio` 停止。t37 以直接调用 `lw_apply_scene_visual` / `lw_visual_on_label` / `lw_audio_on_label` 断言全部映射（截图 `79`～`82`）。

> **v0.8 实现增补（D-065，2026-12-20）·设置页 AI 标注新口径**：`accessibility.rpy` SET-21 标签改为「音频草稿（AI 生成 · 临时资产）」，设置页说明改为“本试玩版美术与音频均为 AI 生成（demo 临时资产）；后续打磨逐步替换。”（D-060 口径）；t05 / t06 / t09 / t10 / t15 / t16 / t19 / t20 截图基线随之重建。
> **v0.9 实现增补（D-067，2026-12-20）·第四幕 4-02《十点前》试读接入**：`01_narrative/ink/act4/4-02-ten-before.ink`（4,354 汉字 / 14 knots / 19 choices；B 线 192 路径 / 2 终态，非 B 线 4 路径 / 1 终态）。`ink_build.mjs` 登记 `a4_02`；`reading_flow.rpy`：`LW_READING_SCENES` 追加 `{"key": "a4_02", "title": "4-02 十点前", "cw": ["01"]}`，`lw_reading_start` 第四幕章卡副标题改「4-01 ～ 4-02（试读）」并在 4-01 后 `call lw_reading_play("a4_02", "4-02 十点前", ["01"], "", "")`，结束屏“共 27 个场景（1-03 沿用示例场景）”“第四幕 4-03 ～ 4-08 尚未接入”。`main_line == "B"` 完整展开（`b_msg → b_stall → b_offer → b_rule → b_choice → b_pact / b_forget / b_farewell → b_tail`）：主选项 ①「每天十点前发个‘在’字。我去不了也说一声。」→ `place = min(place + 1, 2)`；②「我可能记不住。」③「一路顺风。」→ 无变化；三项汇合、无奖惩、`main_line` 不重算、其余轴不改；6 处微选项零变量、手记 3 组、`note_self` 仅在 `b_tail` 引用、`flag_sank` 仅切 `b_offer` 一句叙述。A / C / 空 为简略背景场景（`n_walk → n_door → n_back`）：无主选项、零变量变化、2 微选项、手记 3 组。画面保持 `bg paper` 无立绘（`scene_visuals.rpy` / `audio_layers.rpy` 未改，7 号楼门口与巷口炒粉摊暂无临时背景，不硬配）。`testcases.rpy` 追加 t38（B 线：`main_line="B"`、`place=1` → 5 微选项 → ① → 1 微选项；断言 `place==2`、`main_line` / `w1_pick` 保持 B、其余轴不变、手记 3 组、`note_self` 保持；截图 `83-t38-4-02-choice`）与 t39（非 B：`main_line="A"`、`place=1`、`maintenance=3`、`flag_sank=True`；2 微选项；断言 `place==1`、全轴不变、手记 3 组；截图 `84-t39-4-02-other`）；全量 40 用例 / 67 断言 / 85 截图。

> **v0.10 实现增补（D-068，2026-12-20）·第四幕 4-03《一床被单》试读接入、CW-04 三档与沈青立绘扩用**：`01_narrative/ink/act4/4-03-sheet.ink`（5,455 汉字 / 12 knots / 19 choices；A 线 192 路径 / 3 终态，非 A 线 8 路径 / 1 终态）。`ink_build.mjs` 登记 `a4_03`；`reading_flow.rpy`：`LW_READING_SCENES` 追加 `{"key": "a4_03", "title": "4-03 一床被单", "cw": ["01", "04"]}`（desc：“关系里的催促、条件式的关心与一次站在门口的谈话：姐姐送来晒过的被单，没有像从前那样直接进门。”；summary：“周六上午，姐姐送来一床晒过的被单，站在门口没有进来。你给了她一个回答。”），`lw_reading_start` 第四幕章卡副标题改「4-01 ～ 4-03（试读）」并在 4-02 后 `call lw_reading_play("a4_03", "4-03 一床被单", ["01", "04"], desc, summary)`，结束屏“共 28 个场景（1-03 沿用示例场景）”“第四幕 4-04 ～ 4-08 尚未接入”。CW-04 直接沿用 `lw_reading_play` 已有的三档分支（`skip_no_summary` 直接 return / `skip_summary` 只看摘要 return / 其余先过 `lw_reading_prompt` 再进原文），跳过与播放零变量差异。`main_line == "A"` 完整展开（`scene_start → a_knock → a_ask → a_choice → c_yes → c_yes_talk → c_yes_talk2 → tail` / `c_deflect → tail` / `c_closed → tail → scene_end`）：主选项 ①「（把门打开。）姐，进来坐会儿吧。不过今天别收我屋子。」→ `exposure_A = min(exposure_A + 1, 3)`（姐姐只坐门口小板凳、不收拾，第一次问“最近怎么样”，表“先别贴了”，“这周就见这一次吧”）；②「（把门打开。）……也还好。」→ 无变化；③「（手放在门把上，没有拧。）……我没事。被单你放门口吧。」→ `maintenance = min(maintenance + 1, 5)`；三项汇合、无奖惩、`main_line` 不重算、其余轴不改；6 处微选项零变量、手记 3 组、`note_self` 仅在 `tail` 引用、`maintenance >= 4` 仅切 `scene_start` 起床句、`accuracy_A >= 2` 仅切 `c_yes_talk` 一句话。A / C / 空 为简略背景场景（`n_door → n_back`）：无主选项、零变量变化、3 微选项、手记 3 组。`scene_visuals.rpy`（NA-99）增 `a4_03`：`c_yes` → `shenqing worried`、`c_yes_talk` → `shenqing warm`、`c_deflect` → worried、`n_door` → worried，`tail` / `n_back` / `scene_end` → hide；`c_closed` 不显示立绘；背景保持 `bg paper`。`testcases.rpy` 追加 t40（A 线：`main_line="A"`、`exposure_A=1`、`maintenance=2`、`accuracy_A=2`、`note_self="还撑得住"`；3 微选项 → 主选项 ① → 3 微选项；断言 `exposure_A==2`、其余轴不变、主选项屏无立绘、开门后 `renpy.showing("shenqing")` 为真、`tail` 隐藏、手记 3 组；截图 `85-t40-4-03-choice`）与 t41（非 A：`main_line="B"`、`maintenance=3`、`exposure_A=1`、`exposure_B=2`、`flag_sank=True`；3 微选项；断言全轴不变、手记 3 组、`n_door` 显示 worried、`n_back` 隐藏；截图 `86-t41-4-03-other`）；全量 42 用例 / 69 断言 / 87 截图。
>
> **v0.6 实现增补（D-059，2026-12-19）·CW-02 `# cw-skip` 模板 B（3-08）**：`lw_reading_play(key, title, cw, desc, summary)` 在 CW-04 之前新增 `if "02" in cw:`：`call screen lw_scene_prompt_cw02` → `$ _cw_decision = _return` → `call expression "ink_" + key + "_entry"` → return。生成脚本 `a3_08.rpy` 在 `scene_start` 开头 `call cw_segment_begin("02")`，按 `_cw_decision` 跳 `..._cw1_sum`（摘要一行“那一晚你在堤上坐了很久。后来有人来了。”）或直接跳 `..._cw1_end`（不看摘要），默认（`_cw_decision="play"` 只在设置 `lw_cw02_allow_play=True` 且玩家点“播放这段”时出现）落到 `..._cw1_end` 之前的原文段；摘要 / 不摘要 / 原文三路之后都汇到 `..._cw1_end` 的同一收束与手记，零变量差异，仅 `cw_segment_begin("02")` 在 `_cw_decision=="play"` 时置 `flag_cwc02_played=True`（不参与结局）。`lw_reading_play` 对 3-08 保持 `bg paper`，无立绘。提示卡屏幕 `lw_scene_prompt_cw02` 沿用 SET-13 三档（默认跳过 + 摘要；允许播放仍先询问；跳过且不看摘要）；`lw_timeout_skip` 仍生效。t32（默认跳过）与 t33（允许播放 + `weight_B=2` → 许野变体）覆盖；试读章卡 `3-01 ～ 3-08（试读）`，结束屏“共 24 个场景”。
>
> **v0.5 实现增补（D-056，2026-12-19）·场景画面（`systems/scene_visuals.rpy`，NA-99）**：`image bg_tailor_open = "images/bg/bg_08_tailor_open.png"`（NA-96，BG-08a 1920×1080 临时首版 AI 辅助稿）；`image shenqing warm` / `shenqing worried`（NA-97 / NA-98，900×1350 透明底）；`transform lw_sprite_right` 用 `xalign 0.80 / yalign 1.0 / zoom 0.52`（468×702，基于实际虚拟分辨率 1280×720，底部贴齐、右侧留出「此刻」便签）。`lw_apply_scene_visual(scene_key)` 在 `lw_reading_play` 进场时调用：`a2_02`《改裤脚》/ `a2_06`《灰线》显示 `bg_tailor_open`，其余场景清屏回 `bg paper`。`lw_visual_on_label(label)` 仅在 `lw_current_visual_scene == "a3_07"` 生效：`ink_a3_07_lunch` → `show shenqing warm`；`ink_a3_07_choice` → `show shenqing worried`；`ink_a3_07_tail` / `ink_a3_07_departure` → `show shenqing warm`；`ink_a3_07_scene_end` → `hide shenqing`；通过 `config.label_callbacks.append(lw_visual_label_callback)` 注册（init 999），回调异常吞掉不阻断叙事。t27–t29 直接 `call expression "ink_a3_07_entry"` 不经 `lw_reading_play`，故保持纸面底不受影响；t31 覆盖 2-02 BG 与 3-07 warm → worried → warm → 隐藏顺序（截图 `69`～`71`）。**注**：当前试读窗口/虚拟分辨率为 `gui.init(1280, 720)`，1920×1080 背景由 Ren'Py 自动缩放铺满；正式版是否改 1920×1080 虚拟分辨率待美术终稿时统一评估。

### 6.4 音频层（`audio_layers.rpy`）
- `play music` 不支持同轨叠加 → 用多个独立 channel：`renpy.music.register_channel("bgm_l1", mixer="music", loop=True)` 等 3 条 + `amb` 通道 + `sfx` 通道。
- `maintenance` 变化 → 5 秒 `renpy.music.set_volume(..., delay=5.0)` 平滑调整 `bgm_l2` 至 −3 dB 或恢复；禁止瞬变。
- 环境循环 OGG 无缝（Ren'Py 循环播放 OGG 需注意编码延迟；Phase 7 实测，若接缝可闻则用 WAV 或加 50ms 交叉淡入）。
- **草稿占位（D-055，当前已接入；D-057 用户确认“音频默认保留”，SET-21 默认开启维持不变；D-063 R1 重写；D-066 扩用 3-01 急雨段）**：`LW_AUDIO_AVAILABLE = False`、`LW_AUDIO_DRAFT_AVAILABLE = True`；两个 MP3 占位位于 `game/audio/drafts/`（NA-94 BGM-A 经 R1 处理：0.6 s 交叉淡化无缝 59.400 s / −20.3 LUFS / 真峰值 −3.4 dBFS / 1,127,817 B；NA-95 雨声经 R1 处理：0.35 s 单位 14.873 s ×9 = 133.857 s 无缝平铺 / −22.3 LUFS / 真峰值 −3.1 dBFS / 2,428,262 B；工具 `04_engine/tools/audio_pipeline.py`（NA-117），报告 `03_audio/drafts/r1_report.json`（NA-118）；MP3 播放器层循环接缝待人工试听复核）；`lw_draft_audio_enabled()` 读 `persistent.lw_draft_audio`（SET-21，默认开）；`lw_sync_scene_audio(scene_key)` 进场景开 BGM 占位、雨景（`a2_03` / `a3_03`）开 `amb` 雨声、关闭设置停全部草稿；D-066 起 `lw_audio_on_label` 在 3-01 `ink_a3_01_rain_and_umbrella`（傍晚急雨）按需起播 `amb`，下一场景入口停止；SET-21 标签 / 说明见 D-065；`lw_set_maintenance_layer(maintenance)` 在草稿开启时对 `bgm_l2` 做 `maintenance>=4 → 0.5` 否则 `1.0`（delay 5 s）的整轨近似；`lw_stop_all_audio()` 退出试读 / 原型时调用。草稿为立即停止（`fadeout=0.0`），与正式“永不骤停”的偏差见 `03_audio/audio-plan.md` v0.3 §8。

- **D-069 扩充（2026-12-20）**：`LW_AUDIO_DRAFT_FILES` 10 键（BGM-A / BGM-B《关系》/ 雨声 / 裁缝铺 / 洪闸巷夜 / 安澜堤风 / 低水位夜 / 缝纫机 SFX / 扣子 SFX）；`LW_AUDIO_BGM_SCENES`（关系场景 → BGM-B，其余 BGM-A）；`LW_AUDIO_AMBIENCE_SCENES`（堤风 / 裁缝铺 / 低水位夜 / 雨 / 巷夜）；`LW_AUDIO_SFX_LABELS`（`ink_a4_01_stay` → 缝纫机、`ink_a4_04_c_take` → 扣子）；新增 `voice_ai` 通道（mixer="voice"）、`LW_VOICE_CUES`（label 开头 7 条）与 `LW_VOICE_TEXT_CUES`（4-02 许野「每天十点前……」按台词原文经 `config.all_character_callbacks` 的 `begin` 事件触发，`lw_voice_text_callback` / `lw_voice_on_text`）；`lw_draft_voice_enabled()` 读 SET-22（默认开），`lw_stop_voice()` 在换场 / 关闭 SET-22 时停播；SET-21 改文案为「音乐 / 环境 / 音效草稿（AI 生成 · 临时资产）」，SET-22 为「角色语音草稿（AI 合成音色 · 临时资产）」；修复 3-01 雨声切换（`amb` 正在播 `amb_dike_wind` 时也强制切 `amb_rain`）。
- **已知缺口**：BGM-C《低水位夜》请求被 `text_to_music` 平台版权相似性检查拦截，未重试；夜戏用 `amb_night_low_draft.mp3` + BGM-A；BGM 仍单轨（无 L1 / L2 分轨）；离开场景直接停播（0 s 淡出）。

### 6.6 D-069 画面与配音接入（`scene_visuals.rpy` / `accessibility.rpy`）

- **背景**：`bg_dike_morning` / `bg_dike_dusk` / `bg_alley_night` / `bg_street_rain` / `bg_tailor_closed` / `bg_tailor_workbench` 为 `Movie(..., loop=True)`（5 s VP9 静音微动循环）；`bg_room_night` / `bg_sister_home` 为静态 PNG；`bg_tailor_open`（BG-08a）与 `bg_tailor_workbench` 并存；`LW_VISUAL_BG` 将 26 场映射到 8 张背景（3-09 初始纸面、`dike` / `tail` 换 `bg_dike_dusk`；4-01 `inside` 换 `bg_tailor_open`；4-04 → `bg_tailor_workbench`）。
- **立绘**：新增 `linxiulan calm`（林秀兰）与 `xuye calm`（许野）；林秀兰接入 1-05 / 2-02 / 2-06 / 3-04 `c_knock_2` 起 / 4-01 `inside` 起 / 4-04 `arrive` 起 / 2-09 `w_c`；许野接入 4-02 `b_stall` / `n_walk` / `n_door`；沈青原逻辑保留。
- **设置**：SET-22 默认开，关闭后立即停当前语音且后续 cue 不播，**字幕始终保留、不影响流程与任何机制**；语音音量条 mixer 为 `voice`。

### 6.7 D-070 / D-071 UI 纸面主题与 4-05 接入（`ui_styles.rpy` / `screens.rpy` / `gui.rpy` / `scene_visuals.rpy` / `audio_layers.rpy` / `reading_flow.rpy`）

- **纸面 UI（D-070）**：`ui_styles.rpy` 新增 `lw_choice_on_paper()`（`renpy.get_showing_tags("master")` 有 `bg` 且无 `bg_*` → 纸面场景；有 `bg_*` → 有背景图）与常量 `LW_MAIN_PAPER=#E9E4D9` / `LW_MAIN_BAND=#DDD5C6` / `LW_MAIN_RULE=#B9AE9A` / `LW_MAIN_SOFT=#6E685C` / `LW_MAIN_HOVER=#CFC4AE` / `LW_MAIN_SELECT=#C4BBA8` / `LW_CHOICE_BG=#F4EFE3DC` / `LW_CHOICE_HOVER=#DCCBA4F5`。`gui.rpy`：主 / 游戏菜单底 `#E9E4D9`、accent `#4F6E72`、idle `#5A554C`、hover `#8A5A2B`、selected `#1C2B2C`、interface_text `#23211F`、快捷栏字号 18；Ren'Py 按新调色板自动重生成 `game/gui/*.png` 20 张。`screens.rpy`：`window` 纸色 `#F1ECE2F0` padding `(104,24,104,52)`；`choice` 纸面居中 `xalign 0.5 / yalign 0.46`，有背景图时左对齐 `xalign 0.0 / xoffset 56 / yalign 0.46`，`choice_button` `xminimum 440 / xmaximum 720`、padding `(30,13,34,13)`、spacing 14；`quick_menu` 纸色底条 `#F4EFE3D6` + 18 px；主菜单左侧 286 px 纸带 + 112 号宋体「低水位」+ 动态版本 / 最新场景 / 场景数 + 低水位线 + 7 个导航按钮；`game_menu` 左侧 280 px 纸带 + 宋体 44 号青绿标题；`confirm` 纸面化 +「确定 / 取消」；存档 / 读取 / 偏好设置 / 历史 / 关于等标准界面中文化。
- **4-05 试读与画面（D-071）**：`reading_flow.rpy` 增 `{"key": "a4_05", "title": "4-05 接住 / 没有发生", "cw": ["01"]}`（第 30 场景）；第四幕章卡「4-01 ～ 4-05（试读）」；结束屏“共 30 个场景”“第四幕 4-06 ～ 4-08 尚未接入”。`scene_visuals.rpy` 新增 `bg_bus_stop_rain = Movie(play="video/bg10_bus_stop_rain_loop.webm", loop=True)` 与 `a4_05` 映射：`a_start` / `a_caught` 公交站 + 沈青 `warm`；`ax_start` / `ax_tail` 公交站无立绘；`a_tail` → `bg_room_night` 隐藏沈青；`b_start` / `bx_start` → `bg_alley_night` + 许野 `calm`，`bx_tail` 隐藏许野；`c_start` / `cx_work` → `bg_tailor_workbench` + 林秀兰 `calm`，`cx_pass` → `bg_tailor_closed` + 林秀兰 `calm`，`cx_tail` 隐藏林秀兰；`scene_end` 隐藏三人并回纸面底。
- **4-05 音频（D-071）**：`audio_layers.rpy`：`LW_AUDIO_DRAFT_FILES` 增 `sfx_rain_umbrella`（第 11 键）；`LW_AUDIO_BGM_SCENES["a4_05"] = "bgm_rel_b"`；新增 `LW_AUDIO_AMBIENCE_LABELS`（按 knot 切环境：`ink_a4_05_a_start` / `ax_start` → `amb_rain`，`b_start` / `bx_start` → `amb_alley_night`，`c_start` / `cx_work` / `cx_pass` → `amb_tailor`；`lw_audio_on_label` 在 SFX 前比较 `lw_current_amb_key` 并 1.5 s fadein）；`LW_AUDIO_SFX_LABELS` 增 `ink_a4_05_a_caught` → `sfx_rain_umbrella`、`ink_a4_05_c_tail` / `cx_work` → `sfx_sewing`；`LW_VOICE_TEXT_CUES` 增 3 条核心台词（沈青 / 许野 / 林秀兰）按「」原文触发 `v_shen/v_xu/v_lin_a405_catch.mp3`（`voice_ai` 通道，SET-22 可关，只有接住版出现台词）。
- **4-05 变量与路由**：`globals.ink` 增 `flag_a3_open`（4-03 A 线 ① 置 true）、`flag_b2_pact`（4-02 B 线 ① 置 true）、`flag_e0_happened`、`e0_tail`（4-05 入口写入）；变量 27 → 31。`scene_start` 先重置 `flag_e0_happened=false; e0_tail="X"` 再按 A/B/C 接住条件分流（`ax_start` / `bx_start` / `cx_start`→`cx_work` 或 `cx_pass`）；任何路径都不改写轴、`place`、`main_line`、`weight_*`。

### 6.8 D-072 第四幕收束（4-06～4-08）与七结局卡 / PB-10 一键静音

- **试读流程（`reading_flow.rpy`）**：`LW_READING_SCENES` 追加 `a4_06`《4-06 泥线》/ `a4_07`《4-07 后来的事》/ `a4_08`《4-08 水位》（CW 均 `["01"]`）；第四幕章卡改「4-01 ～ 4-08（试读）」；结束屏 33 场景；主流程 `… → a4_05 → a4_06 → a4_07 → call screen lw_ending_card → a4_08 → lw_stop_all_audio → lw_reading_end`。
- **结局卡**：`LW_ENDING_CARDS` 7 项（`E-0` 对的那句 / `E-A1` 在门口 / `E-A2` 按时 / `E-B1` 并排 / `E-B2` 没开灯 / `E-C1` 有位置 / `E-C2` 隔壁；每项 `title` + `line` 一句台词）；`init python lw_ending_card_data()` 读 `ending_id`；`screen lw_ending_card()` 纸面风格，只显示「结局」+ 标题 + 一句台词 + 「继续」按钮，**不出现 Good / Bad / True、分数、完成度、百分比**。
- **结束屏**：`lw_reading_end` 文案改 33 场景 /“七个结局与片尾字幕已经接入；台词与故事线将由团队继续打磨。”；新增第三个按钮「求助资源」→ `Show("lw_resources")`（与内容警告 / 设置中的资源页同一屏）。
- **画面（`scene_visuals.rpy`）**：新增 `image bg_dike_autumn = Movie(play="video/bg11_dike_autumn_loop.webm", loop=True)`；`LW_VISUAL_BG` 增 `a4_06` / `a4_08` → `bg_dike_autumn`；`lw_visual_on_label` 新增 `a4_06`（全程 `bg_dike_autumn` 无立绘）、`a4_07`（`e_a1` / `e_a2` → `bg_room_night` 无立绘；`e_b1` / `e0_b` → `bg_alley_night` + `xuye calm`；`e_b2` → `bg_room_night` 隐藏许野；`e_c1` / `e0_c` → `bg_tailor_workbench` + `linxiulan calm`；`e_c2` → `bg_tailor_closed` + `linxiulan calm`；`e0_a` / `e0_common` → `bg_dike_autumn` 隐藏全部立绘；`scene_end` 隐藏全部立绘）、`a4_08`（全程 `bg_dike_autumn`）。
- **音频（`audio_layers.rpy`）**：`LW_AUDIO_DRAFT_FILES` 增 `bgm_night_low_l1` / `bgm_night_low_l2`（共 12 键）；`LW_AUDIO_BGM_SCENES` 增 `a4_06` / `a4_07` / `a4_08` → `"bgm_night_low"`；`LW_AUDIO_AMBIENCE_SCENES` 增 `a4_06` `amb_dike_wind` / `a4_07` `amb_night_low` / `a4_08` `amb_dike_wind`；`LW_AUDIO_AMBIENCE_LABELS` 增 4-07 各结局标签（`e_a1` / `e_a2` / `e_b2` / `e0_a` → `amb_night_low`；`e_b1` / `e0_b` → `amb_alley_night`；`e_c1` / `e_c2` / `e0_c` → `amb_tailor`；`e0_common` → `amb_dike_wind`）；`LW_VOICE_TEXT_CUES` 增 3 条（沈青「我买了菜。你要是今天不想让我进去，我把菜放门口就走。」/ 许野「那就第二天再发。我又不催你。」/ 林秀兰「这筐大的分得不对。」）→ 共 13 条语音 cue。
- **BGM-C 双通道**：`lw_sync_scene_audio` 遇 `bgm_night_low` 时停 `bgm_l2` 单轨，同时播 `bgm_l1`（L1 基础环境层）与 `bgm_l2`（L2 极简旋律层）；非双分层场景若 `bgm_l1` 正在播则停止并在 `bgm_l2` 播单轨。`lw_set_maintenance_layer` 仍只调 `bgm_l2` 音量，因此 `maintenance >= 4` 时正好只把 L2 缓降 3 dB（设计要求的“只降旋律层”首次成立）。
- **PB-10 一键静音**：`accessibility.rpy` 新增 `lw_all_muted()`（遍历 `list(_preferences.get_all_mixers()) + ["main"]` 的 mute 状态）与 `lw_toggle_all_mute()`（全部一起切换 mute，异常吞掉，`renpy.restart_interaction()`）；`screens.rpy` `quick_menu()` 在「快读」后新增 `textbutton ("取消静音" if lw_all_muted() else "静音") action Function(lw_toggle_all_mute) text_size 18`；不改音量条数值与 SET-21/22 草稿开关（`variant "touch"` 的 `quick_menu()` 未改）。
- **变量**：`globals.ink` 新增 `ending_id=""` / `ending_tail=""`（31 → 33）；`ink_vars.rpy` / `sources.json` 与 35 个 ink JSON 重生成。
- **自动化**：`testcases.rpy` 追加 t52～t62（总数 63）；清空并重建 `tests/screenshots/`（108 张旧基线归档 `/tmp/lw_shots_v119_backup`，新基线 121 张，含 105～117 共 13 张新图）。

### 6.9 D-074 内部打磨：阅读体验 UI、结局卡三尾与 4-08 收束回响

- **快捷栏（`screens.rpy`）**：桌面 `quick_menu()` 改为「离开 / 阅读与内容」+ 细分隔线（`Solid("#C9BFAD")` 1×18）+「回退 / 历史 / 快进 / 自动 / 存档 / 快存 / 快读 / 静音」两组；`quick_menu` 间距 10，`quick_menu_left` / `quick_menu_right` 间距 2；`quick_menu_frame` 底色 `#F4EFE3E6`、padding `(18,7,18,7)`；`quick_button` padding `(10,3,10,3)`；`quick_button_text` 19 px（移除 3 处 `text_size 18` 单独覆盖）。`variant "touch"` 快捷栏中文化（回退 / 快进 / 自动 / 菜单）并补「静音 / 取消静音」按钮，套 `quick_menu_frame`。
- **历史屏（`gui.rpy` / `screens.rpy` / `accessibility.rpy`）**：`gui.history_height = None`（small variant 同）、`gui.history_spacing = gui.scale(14)`、`history_window` `bottom_padding gui.scale(4)`；`lw_apply_accessibility()` 同步 `style.history_text.font / size / line_spacing` 与 `style.history_name_text.font / size`（100%：24 / 20 px；175%：42 / 35 px），字体与正文一致。
- **结局卡（`reading_flow.rpy`）**：新增 `define LW_ENDING_E0_TAIL_LINES = {"A": ..., "B": ..., "C": ...}`；`lw_ending_card_data()` 在 `ending_id == "E-0"` 且 `ending_tail` 为 A/B/C 时替换台词，标题仍《对的那句》；「继续」`textbutton` 增 `xminimum 280 padding (36,14,36,14)`；无评分词 / 完成度 / 路线字母。「结局卡」注释同步“一句台词”按三尾变化。
- **4-08 补写（`01_narrative/ink/act4/4-08-waterline.ink` → `a4_08.rpy`）**：858 → 1,337 汉字 / 3 knots / 2 choices（不变）；`E-0` 内按 `ending_tail` A/B/C 三尾回响；`E-A1/B1/C1` 共用段后各自回响；`E-A2/B2/C2` 共用段后各自回响；片尾字幕「叙事顾问审读：未启动（V-04，内部预留）」；只读不改任何轴 / `ending_*`。全库 35 个 ink 文件编译通过，正文 94,840 汉字（第四幕 35,773）。
- **测试与工具**：`testcases.rpy` 末尾新增 t63（阅读体验走查，截图 `118`～`121`）与 `label lw_test_polish_start`；t60 强化为 7 张结局卡标题全量断言 + `LW_ENDING_E0_TAIL_LINES` 三尾断言；新增常驻走查 `04_engine/tools/test_finale_variants.mjs`（4-08 九变体 × 四种 `note_self` × 2 路径 = 72 路径，断言只读 / 无回句泄漏 / 无禁用词 / 片尾与落点句必现）。全量 64 用例 / 125 截图 / 资产校验（manifest v0.25）。
- **明确未做**：不送审、不发布试玩、不回收试玩反馈、不替换 AI 素材（D-073）；不改场景顺序、三关系线、四幕结构、7 结局与 `globals.ink` 33 变量；不新增美术 / 音频 / 视频资产。

### 6.5 资产导入与 hash 校验
1. 资产生成/交付 → `02_art/final/`、`03_audio/final/` → 在 `asset-manifest.md` 填 hash；
2. `python3 04_engine/tools/verify_assets.py` 逐条比对 manifest 中的导入文件与工程内副本（不匹配 / 缺失即退出码 1）；
3. 构建流水线：`ink_build → verify_assets → renpy lint → routes.py 自动遍历 → renpy distribute`；
4. `.gitattributes`（LFS）：`*.png *.jpg *.psd *.tga *.wav *.mp3 *.ogg *.mp4 *.mov`；`.gitignore`：`04_engine/renpy/*/game/cache/`、`saves/`、`log.txt`、`traceback.txt`、`errors.txt`、`04_engine/renpy/*/*-dists/`、`build/`；`05_builds/` 的构建产物不入库。

---

## 7. 性能、平台与中文字体

| 项 | 目标 |
|---|---|
| 分辨率/帧率 | 1920×1080，30–60 fps（VN 静态画面）；场景切换 ≤ 300 ms；启动 ≤ 5 s（SSD） |
| 内存 | 常驻 ≤ 512 MB；立绘 ≤ 900×1350 PNG（L2/L3 图按需加载） |
| 平台 | 首版：Windows 10+ x64、macOS 11+（Intel/Apple Silicon）、Linux x64；Android 后补；iOS 不承诺 |
| 中文字体（V-07） | 正文字体（OFL，如 思源黑体 / 霞鹜文楷 二选一实测易读性）、标题衬线体、易读字体；**Phase 7 实测**：CJK 断行规则（Ren'Py 文本 style `language` 相关设置）、标点悬挂/避头尾、175% 字号下不溢出对话框、行距与字形覆盖（简体 GB2312 全覆盖 + 增补） |
| self-voicing（读屏） | 实测 Ren'Py 自带 self-voicing 对中文文本的可用性；不可用则降级为“文本可复制 + 系统 TTS 说明”（记入 accessibility-spec 修订） |
| 构建产物 | `05_builds/`（不入 Git）；记录版本号、构建时间、commit、校验清单 |

---

## 8. 自动遍历测试（`tools/routes.py`）
- 在 Ren'Py 中以无人值守模式运行（`renpy.sh <proj> --command` 或内置 `config.developer` 脚本自动点选），按策略枚举选择：
  1. 全“如实”路径 → 应到 E-C1 或 E-0C（以 ink 层 `test-play.mjs` 为准）；
  2. 全“表演”路径 → E-A2 / E-B2 区间内某结局；
  3. 逐条覆盖 7 个结局 + CW-02 播放/跳过两分支（3-08 试读：t32 默认跳过摘要、t33 允许播放许野变体，两路径零变量差异）+ 3-05 硬编码收缩路径 + 3-06 零变量微选项路径 + 3-07 三分支（是 / 不想让你失望或不是故意 / 我没有）+ 3-09 的 `main_line` 锁定两分支（t34 ④ + `w1_pick="A"`；t35 ② 平局锁 B）+ 4-01《木牌》C 线重开与 `place+1`（t36）+ 4-02《十点前》B 线 ① 约定（`place` 1→2，t38）与非 B 线简略背景零变化（t39）+ 4-03《一床被单》A 线 ① 开门并设边界（`exposure_A` 1→2，t40）与非 A 线简略背景零变化 + n_door 沈青 worried 立绘（t41）+ 音频草稿同步与 SET-21 开关 + 2-02 / 2-06 背景与 3-07 沈青立绘切换顺序（t31）+ 全素材接入映射与 3-01 起雨（t37）；
- 输出：到达结局清单、未到达结局（失败）、不可达 label 清单（失败）、`flag_cwc02_played` 不影响结局路由的断言；
- 与 `ink` 层遍历（`~/Applications/inkjs/test-play.mjs`）结果交叉比对。

---

## 9. 验收标准（原型 → 首版）
- 机制 M-01 ~ M-09（`mechanism-spec.md` 第 8 节）全部通过；
- 无障碍 A-01 ~ A-15（`accessibility-spec.md` 第 9 节）M 级全部通过；
- 内容警告：跳过 3-08 与播放 3-08 的结论路由 100% 一致；跳过过的场景有摘要；跳过次数无任何负面后果；3-09 / 4-01 / 4-02 仅 CW-01 直接播放，4-03 走 CW-04 三档（播放 / 跳过看摘要 / 跳过不看摘要，零变量差异），跳过 3-08 的路径同样可到达 3-09、4-01、4-02 与 4-03（不指名昨夜来者）；
- 7 个结局均可由自动遍历到达；
- `verify_assets` 通过；`renpy lint` 无 error；
- 三个桌面平台各出一次构建，能在干净环境启动并完成 1-03。

---

## 10. 风险

| ID | 风险 | 概率/影响 | 缓解 |
|---|---|---|---|
| R-E1 | V-01 ink→Ren'Py 转换器在受限子集外遇到需求（如 LIST） | 中/中 | 子集白名单够用（我们只用条件与变量）；需要时在 ink 中避开高级特性，写入写作规范 |
| R-E2 | 社区 Python ink runtime 不可用/未维护 | — | 不依赖；仅在转换器路线失败时评估 |
| R-E3 | 中文字体断行/175% 溢出 | 中/中 | Phase 7 第 1 天实测，锁定字体与 style |
| R-E4 | OGG 循环接缝 | 低/低 | WAV 或交叉淡化 |
| R-E5 | Ren'Py 版本升级破坏生成脚本 | 低/低 | 固定 8.6.2 版本；生成物可重现 |

---

## 11. 待确认与变更

| 事项 | 状态 |
|---|---|
| D-101 引擎选型 | **待用户确认**（推荐 A Ren'Py；B Godot+Dialogic/inkgd 仅在确认“Ren'Py 不够用”或 V-01 spike 失败时考虑；C 自建+inkjs 不推荐） |
| D-102 美术风格 / D-103 结局数量 / D-104 是否命名疾病 | 待用户确认（分别在 `visual-direction.md` / `endings.md` / `world-bible.md` 中按推荐方案暂写） |

| 版本 | 日期 | 变更 |
|---|---|---|
| v0.1 | 2026-12-19 | Phase 6 初始版本（不含任何引擎工程代码） |
| v0.2 | 2026-12-19 | D-048：更新状态为 Phase 7.2 已实现；§5 增 `reading_flow.rpy` / `note_card.rpy`；§6.3 增「此刻手记」实现说明、微选项、三轴只读不展示勘误 |
| v0.3 | 2026-12-19 | D-053：3-06《水退了》[S] 接入试读（22 场景，至 3-06）；新增 t26，全量 27 用例 / 60 断言 / 64 截图；§8 遍历覆盖补 3-06 零变量微选项路径 |
| v0.4 | 2026-12-19 | D-054 / D-055：3-07《空白的表》接入试读（23 场景，至 3-07）；新增 t27–t29（3-07 三分支）与 t30（音频草稿），全量 31 用例 / 61 断言 / 69 截图；§6.4 增补草稿接入实现（SET-21、`lw_sync_scene_audio`、maintenance 近似、立即停止偏差）；§8 遍历覆盖补 3-07 与音频草稿 |
| v0.5 | 2026-12-19 | D-056 / D-057：新增 `systems/scene_visuals.rpy`（NA-99：BG-08a 于 2-02 / 2-06，沈青 warm / worried 于 3-07；`lw_sprite_right` 按 1280×720 虚拟分辨率缩放 0.52）；§5 工程树与 §6.3 增补场景画面实现；试读入口 `lw_apply_scene_visual`、`label_callbacks` 切换立绘、设置页新增 AI 辅助稿说明；新增 t31，全量 32 用例 / 61 断言 / 72 截图（lint 4 images / 42 screens）；D-057 音频草稿默认保留（SET-21 默认开）；发行包 v1.12 |
| v0.6 | 2026-12-19 | D-059：试读接入 3-08《坐在堤上的人》（CW-02 · 默认跳过并显示摘要，24 场景）；`lw_reading_play` 增 `"02" in cw` 分支调用 `lw_scene_prompt_cw02` 与 `ink_a3_08_entry`，生成脚本 `# cw-skip` 原文 / 摘要 / 直接汇合三路零变量差异；`LW_READING_SCENES` 增 `a3_08`、章卡与结束屏更新；新增 t32 / t33 与截图 `72`～`75`，t24 截图等待 0.4→1.0 稳定并重建 `57` 基线；全量 34 用例 / 63 断言 / 76 截图、lint 2,217 dialogue blocks / 4 images；manifest v0.16（114 项）；发行包 v1.13 |
| v0.7 | 2026-12-19 | D-062：试读接入 3-09《最低的一格》（W-2，25 场景、第三幕收官）；`globals.ink` / `2-09` 增 `w1_pick` / `main_line`（变量 24 → 26）；`lw_reading_play` 3-09 直接播放（CW-01）；`ink2renpy` / `ink_build` 字符串字面量跳过、`ink_paths` 600 路径；新增 t34 / t35，全量 36 用例 / 64 断言 / 78 截图；lint 2,316 dialogue blocks / 60 menus；发行包 v1.14 |
| v0.8 | 2026-12-20 | D-063 / D-064 / D-065 / D-066：4-01《木牌》接入试读（26 场景，第四幕开篇）与 t36；全素材二次接入（BG-08a / 沈青立绘扩用、视频 NA-119 WebM → 3-01、3-01 急雨段雨声）与 t37；音频 R1（`audio_pipeline.py` 重写 NA-94 / NA-95）；设置页 AI 标注改 D-060 新口径；全量 38 用例 / 65 断言 / 83 截图；lint 2,444 dialogue blocks / 67 menus / 5 images / 42 screens；`verify_assets` 123 项（manifest v0.19）；发行包 v1.15 |
| v0.9 | 2026-12-20 | D-067：第四幕 4-02《十点前》接入试读（27 场景，第四幕 4-01～4-02）与 t38（B 线 ①，`place` 1→2）/ t39（非 B 简略背景，零变量）；全量 40 用例 / 67 断言 / 85 截图；lint 2,602 dialogue blocks（79,977 字符）/ 76 menus / 5 images / 42 screens；`verify_assets` 126 项（manifest v0.20，新增 NA-120～NA-122，NA-10 更新）；发行包 v1.16 |
| v0.10 | 2026-12-20 | D-068：第四幕 4-03《一床被单》接入试读（28 场景，第四幕 4-01～4-03；CW-04 三档）与 t40（A 线 ①，`exposure_A` 1→2）/ t41（非 A 简略背景 + n_door 沈青 worried，零变量）；`scene_visuals.rpy` 沈青立绘扩用至 4-03；全量 42 用例 / 69 断言 / 87 截图；lint 2,771 dialogue blocks（86,110 字符）/ 85 menus / 5 images / 42 screens；`verify_assets` 129 项（manifest v0.21，新增 NA-123～NA-125，NA-10 / NA-99 更新）；发行包 v1.17 |
| v0.11 | 2026-12-20 | D-069：第四幕 4-04《工作台》接入试读（29 场景，第四幕 4-01～4-04）与 t42（C 线 ①，`flag_c3_took=True` / `place` 1→2）/ t43（门槛失败选 ②）/ t44（非 C 简略背景）/ t45（素材扩充包自检）；`scene_visuals.rpy` 8 背景映射 + 6 段 `Movie` 微动循环 + 林秀兰 / 许野立绘；`audio_layers.rpy` BGM-B / 4 环境 / 2 SFX / `voice_ai` / 7 语音 + 原文回调，修 3-01 雨声切换；`accessibility.rpy` SET-22；全量 46 用例 / 411 条 `assert` / 92 张截图；lint 2,881 dialogue blocks（90,515 字符）/ 96 menus / 15 images / 42 screens；`verify_assets` 169 项（manifest v0.22，新增 NA-126～NA-165）；发行包 v1.18 |
| v0.12 | 2026-12-20 | D-070 UI/UX 纸面主题优化（`ui_styles.rpy` `lw_choice_on_paper()` + 纸面色板；`screens.rpy` 主菜单 / 游戏菜单 / 确认框 / 选项 440–720 px 纸色半透明 + 有背景图左让位 / 对话窗 / 快捷栏纸色底条 / 标准界面中文化；`gui.rpy` 配色与 quick_button 18 px；gui 模板图 20 张重生成）+ D-071 第四幕 4-05《接住 / 没有发生》接入试读（30 场景，第四幕 4-01～4-05；E-0 路由 A/B/C 接住版 + A/B/C X 版；`globals.ink` 27 → 31 变量；BG-10 公交站微动循环 / 3 条核心语音 / 雨伞 SFX / `LW_AUDIO_AMBIENCE_LABELS` 按 knot 切环境）与 t46（A 接住）/ t47（B 接住）/ t48（C 接住）/ t49（A-X）/ t50（新素材自检）/ t51（纸面 UI 走查）；全量 52 用例 / 508 断言 / 108 截图；lint 3,099 dialogue blocks（98,769 字符）/ 122 menus / 16 images / 42 screens；v1.19（mac `ded37438…` 105,873,064 B / pc `6fb51638…` 111,700,932 B） |
| v0.13 | 2026-12-20 | D-072：4-06～4-08 试读接入（33 场景）；七结局卡 `LW_ENDING_CARDS`（无评分词）+ 结束屏求助资源按钮；`bg_dike_autumn` + 4-06～4-08 画面 / 环境 / 语音映射；BGM-C 双通道（L1+L2，仅 L2 随 maintenance 缓降）；PB-10 `lw_all_muted` / `lw_toggle_all_mute` + 快捷栏静音；t52～t62（全量 63 用例 / 121 截图）；发行包 v1.20 |
| v0.14 | 2026-12-20 | D-074：快捷栏双组分隔 / 19 px + 触屏中文化静音；历史屏自适应高度 + 阅读字号联动；结局卡 E-0 三尾台词 + 「继续」加宽；4-08 补写 7 结局 + E-0 三尾收束（858 → 1,337 汉字，全库 94,840）；t60 强化 + t63（全量 64 用例 / 125 截图）；4-08 走查工具 72 路径；发行包 v1.21 |
