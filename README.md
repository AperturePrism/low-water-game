# 低水位（low-water）

互动叙事 / 视觉小说向项目。主题：精神疾病作为角色处境的一部分，探讨“共存”而非“治愈/战胜”。

## 当前阶段

**Phase 7（最小可玩循环原型）+ Phase 7.1（加固）已完成：可运行、可测试、可构建；D-101 ~ D-104 已获用户追认。Phase 7.2 正式叙事脚本扩容进行中：第一幕 8 场景完成并二轮扩写，第二幕 2-01～2-09 完成（A 线转折 2-08、关系重心 W-1 2-09），第三幕 3-01《涨水》、3-02《占线》、3-03《四天》（B-转折）、3-04《关着的门》（C-转折）、3-05《巡堤》（B-3，D-051 按新密度：硬编码收缩旁路 + 6 处微选项 + 手记 3 组 + `note_self` 四选一）、3-06《水退了》（[S] 呼吸口，D-053）、3-07《空白的表》（A-3，D-054：主选项 3 项 + `accuracy_A` 判定 / 唯一 −1 例外 + 6 处微选项零变量 + 手记 3 组 + `note_self` 四选一）已写完；全部已通过主菜单「试读正式剧本」接入 Ren'Py（第一幕～第三幕 3-07，共 23 场景、全库 53,855 汉字）。D-045 / D-046 已获批（D-048 / D-049）：3-04～3-07 已落地「此刻手记」非数值词条 + 玩家自述 + 微选项；D-055 已将 AI 音频草稿（NA-94 BGM 60 s / NA-95 雨声 15.22 s，MP3 占位）接入运行期，SET-21 可关闭；D-056 经用户确认“项目短期内不会有人工画师，先采用这份”，Phase B AI 辅助稿作为临时首版运行期美术接入（BG-08a 于 2-02 / 2-06，沈青 warm / worried 于 3-07，`systems/scene_visuals.rpy`，设置页标注“AI 辅助稿 · 非人工重绘终稿”）；D-057 用户确认“音频默认保留”（SET-21 默认开启维持不变）；D-058 确认 3-07 ③ `accuracy_A−1` 保留、3-06 `note_1` 修正；D-059 第三幕 3-08《坐在堤上的人》（CW-02 · 默认跳过并显示摘要，`# cw-skip` 模板 B；试读 24 场景至 3-08）；全量 34 用例 / 63 断言 / 76 截图通过，发行包 v1.13（mac 69,380,930 B `900a3b65…` / pc 75,211,485 B `4dc4434f…`）；Phase B 人工重绘发包任务书 `02_art/phase-b-brief.md` 仍保留，待日后有人工画师时替换。**

- 2026-12-19：Phase 0 用户确认（“Phase0没问题”）；Phase 1–6 完成。
- 2026-12-19：用户睡前授权“我睡了 你自行决断 自己完整先做 我睡醒检验”→ 代决 **D-101 A Ren'Py 8.6.2 / D-102 A 摄影参考 + 有限色板背景、3D 转 2D 半身立绘 / D-103 B 7 结局 / D-104 A 不命名临床诊断**；用户随后回复“按你计划执行”→ **追认 D-101 ~ D-104** 并批准 Phase 7.1 加固。
- Phase 7 + 7.1 已交付（`main`：`d1509ad` + `7fb2740`）：Ren'Py 工程 `04_engine/renpy/low-water/`（1-03《九点四十》最小循环 + 内容警告/跳过/摘要 + 设置最小集 + 离场屏 + 已核实求助资源页 + 开发态中文调试面板）、ink→Ren'Py 工具链、**15 条自动化用例全过（36 断言、33 张截图）**、`routes.py` 25 路径枚举 + 5 条代表路径对账、`verify_assets.py` 14 项通过、构建包 `05_builds/dist/low-water-0.1.0-prototype-{mac,pc}.zip`。
- 验收报告：`00_docs/phase7-report.md` v1.1（PB 通过 10 项、部分通过 2 项：PB-10 无一键静音、PB-12 未在解压后的 `.app` 实机双击）；运行方式：`05_builds/README.md`；求助资源来源：`06_reference/crisis-resources.md`。
- 尚未产出任何最终美术 / 音频资产：当前运行期美术为 **AI 辅助稿 · 临时首版美术（D-056，非人工重绘终稿）**——BG-08a（2-02 / 2-06）+ 沈青 warm / worried 立绘（3-07），其余场景仍为纯色纸面 UI + 思源黑体/宋体；`LW_AUDIO_AVAILABLE = False`，运行期仅有 AI 音频草稿占位 NA-94 / NA-95（D-057 确认默认保留，SET-21「音频草稿（AI 占位）」默认开、可关闭）。

## 目录地图

| 目录 | 用途 | 当前内容 |
|---|---|---|
| `00_docs/` | 立项、项目宪法、伦理边界、决策记录、规格、验收 | `project-charter.md`（v0.2）、`ethics-guidelines.md`（v0.2 真实展现校准）、`content-warning-plan.md`（v0.2）、`mechanism-spec.md`（v0.4）、`accessibility-spec.md`（v0.2）、`state-panel-proposal.md`（v1.2 已采纳）、`asset-roadmap.md`（v1.1 已拍板）、`production-plan.md`、`asset-manifest.md`（v0.13）、`engine-spec.md`（v0.3）、`prototype-brief.md`、`phase7-report.md`（v1.1）、`decision-log.md` |
| `01_narrative/` | 世界观、角色、关系线、四幕大纲、分支表、结局表、示例场景 | `world-bible.md`、`characters.md`、`relationship-lines.md`、`four-act-outline.md`、`branch-map.md`、`endings.md`、`sample-scene.md` |
| `01_narrative/ink/` | ink 正式叙事脚本与编译产物 | `globals.ink`（24 个全局变量）；`act1/`（1-01～1-08，7 个正式场景 + 1-03 `sample-scene.ink`）；`act2/`（2-01～2-09）；`act3/`（3-01～3-07；3-04～3-07 含 D-045 / D-051 / D-053 / D-054 手记 + 微选项新密度；3-07 含 D-054 三选项与 `accuracy_A` −1 例外）；`prototype/cw02-stub.ink`（CW-02 演示占位，非正式剧本）；各目录 README 含场景表/门槛/连续性/伦理自查 |
| `01_narrative/prototypes/` | Twine 叙事沙盒（不进引擎工程） | `low-water-sandbox.twee` → `low-water-sandbox.html`（Harlowe 3，可直接用浏览器打开试玩） |
| `02_art/` | 视觉方向、角色设定、场景/CG/UI 需求 | `visual-direction.md`、`art-agent-brief.md`、`phase-b-brief.md`（Phase B 人工重绘发包任务书 v1.0：BG-08 开门 + 沈青）、`phase-b-deliverables/`（画师子 Agent Phase B 交付包：BG-08a 清洁版 + 沈青 base/warm/worried + 标注预览 + 自查；AI 辅助稿，D-056 用户批准作临时首版运行期美术）、`moodboard/`（10 张 `ai-draft_` 情绪板 AI 草稿 + 风格评审）、`video-drafts/`（1 条 AI 微动草稿） |
| `03_audio/` | BGM / 环境音 / 音效需求 | `audio-plan.md`（v0.4，D-057 草稿默认保留）、`drafts/`（NA-82 BGM / NA-83 雨天环境 AI 草稿，均非最终资产；运行期占位 NA-94 / NA-95 在 `game/audio/drafts/`） |
| `04_engine/` | 引擎工程与正式代码 | `renpy/low-water/`（Ren'Py 8.6.2 原型工程）、`tools/`（`ink2renpy.mjs`、`ink_build.mjs`、`ink_check.mjs`、`ink_paths.mjs`、`verify_assets.py`、`routes.py`、`routes_enumerate.mjs`） |
| `05_builds/` | 构建产物（不入 Git） | `README.md`（运行/构建/校验说明）；`dist/` 下 mac/pc 原型 zip（不入库） |
| `06_reference/` | 竞品拆解、参考 | `competitor-analysis.md`、`crisis-resources.md`（V-05 求助资源核实）、`gmi-reference-map.md`（D-047 GMI 参考映射，只读参考不抄正文） |
| `07_playtest/` | 试玩计划、问卷、模板、人工体验与缺陷记录 | `playtest-plan.md`、`playtest-questionnaire.md`、`round-TEMPLATE.md`、`round-00-client-manual-01.md`、`round-00-client-manual-02.md`、`bug-log.md`（BUG-001 gui7 启动崩溃） |
| `08_legal/` | 授权、顾问协议、合规材料 | 仅 `.gitkeep`（顾问协议待起草，V-04） |

## 先读哪份

1. `00_docs/project-charter.md` —— 项目宪法（最高约束文档，含工具与管线约束）
2. `00_docs/ethics-guidelines.md` —— 伦理边界与写作守则
3. `00_docs/content-warning-plan.md` —— 内容警告与可跳过机制
4. `00_docs/decision-log.md` —— 决策日志（含待确认的 D-101 ~ D-104、待确认 D-008、待验证 V-01 ~ V-07）
5. `00_docs/engine-spec.md` 与 `00_docs/prototype-brief.md` —— Phase 6 规格与验收标准（Phase 7 依据）
6. `01_narrative/prototypes/low-water-sandbox.html` —— 用浏览器直接打开，可试玩最小循环

## 阶段路线

- ✅ Phase 0 项目宪法与伦理边界（用户已确认）
- ✅ Phase 1 竞品与定位
- ✅ Phase 2 叙事圣经（含 ink 示例场景与 Twine 沙盒）
- ✅ Phase 3 机制规格
- ✅ Phase 4 内容警告与无障碍
- ✅ Phase 5 制作计划与资产清单（含视觉方向、音频计划、试玩计划）
- ✅ Phase 6 可试玩原型规格（`engine-spec.md` + `prototype-brief.md`）→ **⏸ 停下等待确认：引擎选型 / 美术风格 / 结局数量 / 是否命名疾病**
- ✅ Phase 7 首轮完成（2026-12-19，代决后执行）：Git LFS 配置 → V-01/V-07 验证 → 最小循环 → 内容警告/跳过 → 自动化验收 → 构建（mac + pc）→ 验收报告
- ✅ Phase 7.1 加固（2026-12-19，用户追认后）：求助资源核实写入（V-05 已解决）→ 175% 用例（PB-09 通过）→ PB-08 交互自动化（通过）→ 调试面板中文化 → 重建 mac/pc 包 → `phase7-report.md` v1.1
- ✅ 叙事扩容第一批（2026-12-19，Phase 7.2）：第一幕正式 ink 脚本 8 场景齐全（`01_narrative/ink/act1/` 7 个场景 + `sample-scene.ink` 1-03），`globals.ink` 统一直觉变量；`ink_check.mjs` 编译通过、`ink_paths.mjs` 18 条新路径全通 0 死路；约 1.02 万汉字（预算 46%，二轮扩写）；详见 `01_narrative/ink/act1/README.md`
- ✅ 第一幕二轮扩写 + 第二幕开篇（2026-12-19，Phase 7.2b）：第一幕 11,652 汉字（53%，加入 `maintenance ≥ 4` / `exposure_A ≥ 1` / `flag_a1_hesitated` 叙述变体）；`act2/2-01-the-table.ink` 3 路径 3 终态与 branch-map 一致；详见 `01_narrative/ink/act2/README.md`
- ✅ 第二幕 2-02《改裤脚》（C-1）+ 2-03《梅雨》（2026-12-19，Phase 7.2c）：act2 2-01 ~ 2-03（3,602 汉字、9 路径）
- ✅ 第二幕 2-04《外号》（B-1）+ 2-05《家宴》（A-2）+ 2-06《灰线》（C-2）（2026-12-19，Phase 7.2d）：act2 现有 2-01 ~ 2-06（8,787 汉字、18 路径、15 个 ink 文件编译通过、`ink_paths` 全通）；详见 `01_narrative/ink/act2/README.md` v0.3 与 D-037
- ✅ Phase 7.2 交互接入（2026-12-19，D-038）：ink 转换器扩展 + 13 个正式场景注册进 Ren'Py + `reading_flow.rpy` 试读流程（主菜单「试读正式剧本」：1-01～1-08 → 2-01～2-06）；16 用例 / 39 断言全过；重建 mac/pc 发行包
- ✅ 第二幕 2-07《两点十七分》+ 2-08《提前的勾／表上的空格》（A 线转折：双版本、① 说实话门槛、`accuracy_A` 判定 2/1/0）+ 2-09《蝉》（W-1，幕末）完成第二幕（2026-12-19，D-039）：act2 现有 2-01～2-09（15,337 汉字、26 路径；全库 18 个 ink 文件 25,811 汉字）；变量 `+1` 处统一加 clamp；试读接入 2-07～2-09（CW-07 提示卡）；新增 `lw_t16_act2_tail_smoke`，17 用例 / 42 断言 / 39 截图全过；详见 `01_narrative/ink/act2/README.md` v0.4 与 D-039
- ✅ 第三幕 3-01《涨水》（[S] + `exposure_B` 首次机会：许野来图书馆帮忙后台阶闲坐，①「我看见了。……就是不想点开。」→ `exposure_B+1`，D-040 落实用户采纳的推荐 A）+ 3-02《占线》（[G] 选项收缩第一次极端演示：姐姐一天四通电话；`maintenance>=4` 四处隐藏“解释 / 设限 / 如实”并给收缩旁白，`maintenance==5` 四通电话各只剩 1 个选项；`accuracy_A>=2` 只改第四通如实台词）（2026-12-19，D-040）：act3 现有 3-01～3-02（6,259 汉字、57 路径；全库 20 个 ink 文件 32,070 汉字）；整合串联 3,024 终态 0 越界，`exposure_B` ∈ {0,1}；试读接入第三幕（章节卡“第三幕　维持策略失效”，共 18 场景）；新增 t17、t18，19 用例 / 49 断言 / 44 截图全过；详见 `01_narrative/ink/act3/README.md` v0.1 与 D-040
- ✅ 第三幕 3-03《四天》（**B-转折**：①「我不能再这样待下去了。」需 `exposure_B >= 1`（且 `maintenance <= 3`）→ `exposure_B+1` + `accuracy_B` 判定 2/1/0；②「嗯。挺好的。」→ `maintenance-1` + `flag_sank=true`；③ 拿起外套下楼 → `exposure_B+1`；`exposure_B == 0` 时原位“你张了张嘴，没出声。”；`accuracy_A >= 2` 时周六“只发一条消息”→ 周日才开始 11 通未接来电；CW 01/07 提示卡）（2026-12-19，D-041）：act3 现有 3-01～3-03（10,498 汉字、59 路径；全库 21 个 ink 文件 36,309 汉字）；整合串联 6,888 终态 0 越界，`exposure_B` ∈ {0,1,2}、`accuracy_B` ∈ {0,1,2}；试读接入第三幕 3-01～3-03（共 19 场景）；新增 t19、t20，21 用例 / 51 断言 / 48 截图全过；详见 `01_narrative/ink/act3/README.md` v0.3 与 D-041
- ✅ 真实展现校准（**D-042**，用户指示“伦理自查太保守，既然作为真实体验，就应该真实展现”）：`ethics-guidelines.md` v0.2 新增 §4.10 反过度净化（R1–R8 硬红线不动）；3-03 正文写实修订 3,120 → 4,239 汉字（结构 / 变量 / 门槛 / 结算未动）：镜子写身体与闪过的念头（“别让姐看见”、药盒还在 5 号楼）、四天写时间与气味、许野少一点“正确答案”多一点笨拙；禁用词扫描校准为只拦诊断名 / 药名 / 贬义 / 自伤方法词
- ✅ 写实回修第一批（**D-043**，用户指示“那就按你说的，把可写清单都写进去”）：第一幕 7 场 + 第二幕 9 场正文补写实（身体体感 / 医疗流程重量 / 粗糙口语，共 58 处；不改分支 / 变量 / 门槛 / 结算）；act1 10,261 → 11,216、act2 15,337 → 16,486 汉字（全库 36,309 → 38,413）；路径 / 终态与改前逐项一致；21 用例 / 51 断言 / 48 截图全过；重建 mac/pc 包；详见 `01_narrative/ink/act1/README.md` v0.2、`01_narrative/ink/act2/README.md` v0.5 与 D-043
- ✅ 写实回修第二批 + 第三幕 3-04《关着的门》落地（**D-044**，用户指示“都做 然后配图之类的 也是时候该另开子Agent跟进一下了”）：3-01 / 3-02 正文写实回修（+485 / +509 汉字，各 16 处，仅正文）；新增 3-04《关着的门》（C-转折，3,394 汉字，12 knots / 2 choices，CW 01）：铺子连关三天（“今日休息”木牌），周三～周六，① 敲门需 `exposure_C >= 1` → `exposure_C+1` + `accuracy_C` 判定 2/1/0，② 没敲 / ③ 发微信不结算，`exposure_C == 0` 原位收缩旁白；`accuracy_C` 判定 2 = `exposure_C>=2 and maintenance<=2`、1 = `exposure_C>=2`、0 不可达保留；试读接入第三幕 3-01～3-04（共 20 场景）；整合串联 164,030 路径 / 9,184 终态 / 0 越界；新增 t21、t22（23 用例 / 53 断言 / 52 截图；`t01_boot` 起始重置 persistent 偏好修复截图基线漂移）；重建 mac/pc 包；另起美术子 Agent（`02_art/art-agent-brief.md` v1.0）并完成 Phase A：`02_art/moodboard/` 10 张 `ai-draft_` 情绪板草稿（NA-71～NA-80，AI 辅助 · 需人工重绘，非最终资产）；详见 `01_narrative/ink/act3/README.md` v0.4、`00_docs/asset-manifest.md` v0.9 与 D-044
- ✅ **人工体验反馈落地（D-045 → D-048，2026-12-19）**：用户“那就全按推荐来”批准 → `00_docs/state-panel-proposal.md` v1.0；3-04《关着的门》试点完成——`globals.ink` 增 `note_1..note_5` / `note_self`（24 变量）；3-04 写 6 组手记词条 + 5 处不改变量的微选项（3,394→3,979 汉字）；新增 `systems/note_card.rpy`（NA-84）：右上角折角便签「此刻」（点击 / `H` / 手柄 Y）、词条变化自动翻开 1.6 秒（SET-20 可关）、「我现在……」三词卡 / 自由写 ≤12 字 / 留空；无数字、无条形、无色义、无图标、无提示音；`lw_gate6` 59 断言全过、`lw_chain6` 9,184 终态不变；全量 24 用例 / 56 断言 / 57 截图通过；发行包 v1.8（mac `3120da8…` / pc `2e24959…`）；文档同步 mechanism-spec v0.2 / project-charter v0.2 / engine-spec v0.2 / accessibility-spec v0.2 / act3 README v0.5 / asset-manifest v0.11
- ✅ **后续素材路线（D-046 → D-049，2026-12-19）**：用户“那就全按推荐来”拍板 R1–R6 → `00_docs/asset-roadmap.md` v1.1：静态图 F1 先人工重绘 BG-08 开门 + 沈青锚点；视频 V-A 2.5D 分层微动 + V-B 实拍空镜混用，首版先做 2 条微动；音频人工 / 自录为主、AI 只需方向参考；不全程配音（仅可选 1–2 条道具级语音）；接入顺序先音频 → 静态图 → 视频。首批 AI 草稿 NA-81（BG-01 水位标尺微动 5.06 s mp4）、NA-82（BGM-A 草稿 60 s m4a）、NA-83（雨天环境草稿 15.2 s WAV）已登记 `asset-manifest.md` v0.11，全部标“AI 辅助草稿 · 不得作为最终资产”
- ✅ **D-050 发行包启动修复 + D-051 3-05《巡堤》落地 + D-052 文档收尾（2026-12-19）**：用户“你直接打开我看看”暴露 mac 发行包 `guisupport.rpy` 无条件导入 SDK `gui7` → 改为存在才导入（`07_playtest/bug-log.md` BUG-001），解压启动无 traceback；用户“目前基本没问题 可以继续往下推了”后 3-05《巡堤》按新密度落地（3,673 汉字、9 knots、128 路径 / 2 终态；②「你去吧，我留在这儿。」→ `exposure_B+1`、③（没说话。）无变化、“好”只作硬编码收缩旁白；6 处微选项零变量；手记 3 组 + `note_self` 四选一），接入试读 21 场景，新增 t24 / t25，全量 26 用例 / 59 断言 / 61 截图通过；`lw_gate7` 31 PASS、`lw_chain7` 15,264 终态 / 0 越界；重建发行包 v1.9 并实机启动验证；`02_art/phase-b-brief.md`（Phase B 发包任务书）与 `00_docs/group-announcement-2026-12-19.md`（群公告）产出；文档同步：D-050 / D-051 / D-052、manifest v0.12（91 项通过）、builds README v1.9、act3 README v0.6。
- ✅ **D-053 3-06《水退了》[S] 呼吸口落地 + 收尾（2026-12-19）**：用户“那继续往下写项目吧”后按新密度写 3-06（3,086 汉字、8 knots、64 路径 / 1 终态、零变量变化；无主选项 / 无结算、6 处微选项 + 手记 3 组 + `note_self` 四选一；沙袋撤离、水尺泥线、滩涂回照、沈青“明天周六过来吃饭”接 3-07），接入试读 22 场景并新增 t26，全量 27 用例 / 60 断言 / 64 截图通过；`lw_gate8` 37 PASS、`lw_chain8` 终态不变 / 0 越界；全库 24 文件 50,169 汉字；`verify_assets.py` 94 项通过（manifest v0.13）；重建发行包 v1.10 并 mac 实机启动验证；文档同步：act3 README v0.7、builds README v1.10、state-panel v1.2、mechanism-spec v0.4、engine-spec v0.3、D-053。
- ✅ **D-054 3-07《空白的表》（A-3）+ D-055 音频草稿接入（2026-12-19）**：用户“目前基本没问题 可以继续往下推了”，随后“按下一轮建议继续写下去 最后接入音频的草稿”，并要求判断能否承担画师工作（已另开 Phase B 画师子 Agent）。3-07 落地（3,687 汉字、14 knots、192 路径 / 3 终态；①「是。」→ `exposure_A+1` + `accuracy_A` 判定 2（`exposure_A>=3 and maintenance<=2`）/ 1（`exposure_A>=2`）/ 0；②「我只是不想让你失望。」（`exposure_A>=2`）/「我不是故意的。」→ `exposure_A+1` + `accuracy_A=max(accuracy_A,2)`；③「我没有。」→ `accuracy_A=max(0,accuracy_A−1)`，A-3 唯一只降不升例外；6 处微选项零变量 + 手记 3 组 + `note_self` 四选一）；3-06 `note_1` 修正为“明天中午去姐家”（3,086→3,085 汉字）；接入试读 23 场景并新增 t27–t30；全库 25 文件 53,855 汉字；`lw_gate9` 56 PASS / `lw_gate8` 37 PASS；全量 31 用例 / 61 断言 / 69 截图通过；发行包 v1.11（mac `cbaeb915…` 63,450,019 B / pc `7a6d066a…` 69,280,088 B）重建并通过 zip 校验与 mac 实机解压启动；`verify_assets.py` 99 项通过（manifest v0.14，新增 NA-91～NA-95）；音频草稿 NA-82 / NA-83 转 MP3 后接入 `audio_layers.rpy`，SET-21 可关闭，偏差见 `03_audio/audio-plan.md` v0.3 §8；文档同步：D-054 / D-055、act3 README v0.8、mechanism-spec v0.5、accessibility-spec v0.3、state-panel-proposal v1.3、audio-plan v0.3、engine-spec v0.4、builds README v1.11。
- ✅ **D-056 临时首版 AI 辅助美术接入 + D-057 音频默认保留 + D-058 确认收尾（2026-12-19）**：用户“项目短期内是不会有人工画师的了 先采用这份吧 / 音频默认保留 / 后面的按你推荐来做”。Phase B 交付包经主 Agent 验收（`02_art/phase-b-deliverables/`，NA-100～NA-107）；清洁版 BG-08a、沈青 warm / worried 入引擎（NA-96～NA-98），新增 `systems/scene_visuals.rpy`（NA-99）：2-02《改裤脚》/ 2-06《灰线》显示 BG-08a，3-07《空白的表》按 lunch → choice → tail/departure → scene_end 显示 warm → worried → warm → 隐藏；`lw_sprite_right` 按虚拟分辨率 1280×720 设为 `xalign 0.80 / yalign 1.0 / zoom 0.52`（修正初版 0.70 导致的头部裁切）；设置页新增“AI 辅助稿（首版临时美术，非人工重绘终稿）；音频为 AI 草稿占位”说明；新增 t31，全量 32 用例 / 61 断言 / 72 截图通过；`lint` 2,171 dialogue blocks / 53 menus / 4 images / 42 screens；`verify_assets` 111 项通过（manifest v0.15）；发行包 v1.12（mac `2b67b433…` 69,362,280 B / pc `0677ccf1…` 75,192,889 B）实机启动无 traceback；文档同步：D-056～D-058、charter v0.3、ethics v0.3、audio-plan v0.4、engine-spec v0.5、builds README v1.12、manifest v0.15、act3 README、Phase B README 附记。
- ✅ **D-059 3-08《坐在堤上的人》（CW-02 · 默认跳过并显示摘要）落地（2026-12-19）**：新增 `01_narrative/ink/act3/3-08-person-on-dike.ink`（1,605 汉字 / 2 knots / 1 路径 1 终态 / 0 选项 / 零变量改动）；只写“不想再撑下去了”的念头（明确“没有形状，也没有下一步”），不写方法 / 过程 / 工具 / 画面；后到的人按当前权重静态分沈青（“姐不问你”+ 薄外套）/ 许野（“我也坐会儿”+ 拧松盖的水）/ 林秀兰（“坐吧。我不催你”+ 半盖热水）/ 巡堤老陈四变体，都不问“你怎么了”、不拯救；沈禾在路灯亮透时自己站起来。`reading_flow.rpy` 接入 `# cw-skip` 模板 B（默认跳过 → 摘要「那一晚你在堤上坐了很久。后来有人来了。」→ 共用收束与手记；设置允许播放才出现“播放这段”，两路径零变量差异，仅 `flag_cwc02_played` 不同）；试读 24 场景，章卡 `3-01 ～ 3-08（试读）`；新增 t32（默认跳过）/ t33（允许播放 + `weight_B=2` 许野变体），并把 t24 便签截图等待 0.4→1.0 稳定后重建 `57` 基线；全量 34 用例 / 63 断言 / 76 截图通过，`lint` 2,217 dialogue blocks / 53 menus / 4 images / 42 screens，`verify_assets` 114 项通过（manifest v0.16，NA-108～NA-110），发行包 v1.13（mac `900a3b65…` 69,380,930 B / pc `4dc4434f…` 75,211,485 B）实机启动无 traceback；文档同步：D-059、engine-spec v0.6、builds README v1.13、act3 README v1.0 §15、manifest v0.16。
- ⏳ 下一步：写 3-09《最低的一格》（W-2：撑不住之后想到谁 → 姐姐 / 许野 / 林师傅 / 谁也没想到，与 W-1 合计锁定 `main_line`，平局取 W-2）→ 第四幕；按用户人工体验反馈（选项仍偏少、期望可见状态列表 / 玩家自定义状态感受）继续整理 `state-panel-proposal` 并在新场景试点；音频草稿试听反馈与人工 / 自录正式音频；其余 16 场回补手记 / 微选项；第二幕 2-01～2-06 与第一幕字数缺口继续补；PB-10 一键静音与 PB-12 Windows/Linux 实机双击

## 本机工具（预装，不构成选型结论）

git 2.54.0 / git-lfs 3.8.1 / Python 3.14.7 / Node v22.23.2 / .NET SDK 11.0.101 / Godot 4.8 / Ren'Py 8.6.2 SDK（`~/Applications/renpy-8.6.2-sdk/`）/ tweego 2.1.1（`~/Applications/tweego/`）/ inkjs（`~/Applications/inkjs/`，含 `compile-ink.mjs`、`test-play.mjs`、`check-vars.mjs`）。inklecate 未安装完成（inkjs 已可替代编译）。