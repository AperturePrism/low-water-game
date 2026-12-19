# 《低水位》配图 / 美术子 Agent 任务书（v1.0）

| 字段 | 内容 |
|---|---|
| 日期 | 2026-12-19（D-044） |
| 发起 | 主 Agent（项目总监）→ 美术子 Agent（OrganizerAgent） |
| 依据 | 用户 2026-12-19 指示：“配图之类的 也是时候该另开子Agent跟进一下了 考虑考虑怎么做” |
| 关联 | `02_art/visual-direction.md`、`00_docs/production-plan.md` 第 3 节、`00_docs/asset-manifest.md`、`00_docs/ethics-guidelines.md` 4.8、`00_docs/project-charter.md` 11.4、`01_narrative/ink/act3/3-04-closed-door.ink`（D-044 新增） |

---

## 1. 这个子 Agent 负责什么 / 不负责什么

**负责（配图与美术跟进）**

- 把 `visual-direction.md` 的方向落成可看的**情绪板 / 构图草图 / 色彩探索**，让团队能“看着图讨论”，而不是只讨论形容词。
- 为每个资产（BG / CG / 立绘）产出**参考图集 + 生图提示词全文 + 色板与禁止项核对**。
- 维护 `02_art/moodboard/` 目录与索引、`manifest-addendum.md`（待主 Agent 合入 `00_docs/asset-manifest.md` 的行）。
- 每轮交付时给出**人工重绘时的执行提示**（哪里 AI 草图不可用、哪里需要摄影参考）。

**不负责（硬边界）**

- **不改** `01_narrative/`（剧本）、`04_engine/`（引擎 / 测试 / 生成物）、`05_builds/`、`00_docs/` 下的任何文件。
- **不执行** `git add / commit / push`；不装插件、不改 `.gitattributes` / `.gitignore`。
- **不产出“最终游戏资产”**：`02_art/final/` 在本阶段不创建；所有图片一律是 AI 辅助草稿，只进 `02_art/moodboard/`。
- **不直接改** `00_docs/asset-manifest.md`：把待合并行写进 `02_art/moodboard/manifest-addendum.md`（含 size、sha256、标注），由主 Agent 合入并跑 `verify_assets.py`。
- 不碰真实人物肖像，不模仿在世艺术家或受版权保护的具体作品 / 角色风格。

> 说明：项目宪法写“项目全部在本机本地运行，不使用云电脑或远程 Agent”。本轮子 Agent 只做美术探索（文档 + AI 草稿）与目录维护，不接触引擎构建与本机运行环境；若子 Agent 环境与本机隔离，产物以回报的路径 + `env_id` 为准，主 Agent 负责核对、落盘与合入。

---

## 2. 必读输入（先读后做）

1. `02_art/visual-direction.md`（色板、四幕色彩脚本、光线构图、角色 brief、AI 规范、风格锚点评审 §8）
2. `00_docs/production-plan.md` 第 3 节（BG-01～BG-15、CG-01～CG-05、立绘 4 角色）
3. `00_docs/asset-manifest.md`（既有条目格式与 NA 编号规则）
4. `00_docs/ethics-guidelines.md` 4.8（AI 图像使用边界）与 `00_docs/decision-log.md` D-102（风格选项 A）
5. 剧本文本：`01_narrative/ink/act3/3-04-closed-door.ink`、`3-03-four-days.ink`；需要更多语境时读 `01_narrative/world-bible.md` / `characters.md`

---

## 3. 本轮任务（Phase A：情绪板与构图草图，不排最终资产）

### A1. 目录与索引

- 建立 `02_art/moodboard/`（若已存在先看有什么，不覆盖）。
- 写 `02_art/moodboard/README.md`：情绪板索引——每张图的资产编号、一句说明、对应剧本场景、使用的色板（HEX）、提示词全文、工具与日期、**“AI 辅助草稿，仅用于情绪板 / 构图探索，不得作为最终游戏资产”** 的显式标注。

### A2. 生成 8–10 张 AI 草稿（`ai-draft_` 前缀，PNG，16:9 为主）

优先级从高到低（至少完成前 5 项，其余尽力）：

| 序号 | 文件名（建议） | 对应资产 | 画面要点 → 提示词方向（中文即可） |
|---|---|---|---|
| 1 | `ai-draft_bg08_closed.png` | BG-08 秀兰裁缝铺内（关门变体） | 从巷子里看拉到底的卷帘门、门把手上挂的木牌“今日休息”（红漆、旧木、边角磨白），雨后湿漉漉的台阶与反光；阴天漫射光，低饱和 |
| 2 | `ai-draft_cg04_closed-door.png` | CG-04《关着的门》 | 雨后的巷子，沈禾站在裁缝铺门口的**背影**（清瘦、略含胸、深色宽外套、帆布包），门关着，木牌“今日休息”，台阶小水洼映着对面灯管；人物在画面一侧，水平线稳定；不要正脸、不要夸张情绪 |
| 3 | `ai-draft_bg07_dike-street.png` | BG-07 堤下街 | 南方小城旧街：杂货铺、面馆、五金铺、裁缝铺门脸，褪色的招牌，水退后的水痕与湿水泥地；阴天 |
| 4 | `ai-draft_bg01_gauge-morning.png` | BG-01 安澜堤（水位标尺，晨） | 石阶、白底红字水位标尺、石碑“警戒水位”、黄浑的江面与红白警戒线；晨间阴天，画面安静 |
| 5 | `ai-draft_bg08_open.png` | BG-08 秀兰裁缝铺内（开门） | 缝纫机、案板、暖瓶、搪瓷缸、矮桌上一盒杂扣子、挂着的灰线与划粉、旧布；桌角一盏台灯；暖光偏黄但克制 |
| 6 | `ai-draft_cg03_four-days.png` | CG-03《四天》 | 拉着窗帘的房间，光线从门缝挤进来；外卖盒、旧毛巾、小电锅；**不出现镜子扭曲 / 碎片 / 人脸** |
| 7 | `ai-draft_sp_lin.png` | 林秀兰立绘 brief | 瘦、背直、手稳；木簪盘发；藏蓝罩衫（`#3E4A5C` 低饱和）；神态平淡，微微眯眼；**不要慈祥老奶奶、不要苦难深重**；半身，背景简单 |
| 8 | `ai-draft_sp_shen-he.png` | 沈禾立绘 brief | 清瘦、略含胸、头发随手一扎、宽大深色外套；疲惫但干净；**不要苍白病容、不要黑眼圈夸张、不要漂亮精修** |
| 9 | `ai-draft_sp_shen-qing.png` | 沈青立绘 brief | 挺直利落，比沈禾高半个头，短卷发，针织开衫（旧纸黄 / 苔绿），帆布包；温和但着急的神情；不要脸谱化“控制狂” |
| 10 | `ai-draft_sp_xu-ye.png` | 许野立绘 brief | 高、驼背、手插兜或蹲着，洗得发白的运动外套（水灰蓝），口袋旁扳手，虎牙；先自己笑的那种；不要痞帅偶像 |

**硬规则（每张都要对照）**

- 色板只用 `visual-direction.md` §2.1 的 9 色及其明度变化；红色只出现在水尺红字 / 警戒线 / 裁缝铺木牌。
- 禁止项：扭曲变形、重影、碎片化、故障艺术、伤口 / 工具特写、惊悚向光影、霓虹暗黑滤镜、“冷蓝=状态差 / 彩色=好转”的二元编码。
- 每张画面至少一个“可触摸”的日常物件（包子、搪瓷杯、扣子盒、卷尺、晾衣杆、书堆……）。
- 图里的中文（如木牌“今日休息”）若生成不准，**不要用扭曲假字当成品**：在 README 里如实记“文字需人工重绘时补上”；或改为不含文字的构图草稿。
- 文件名一律 `ai-draft_` 前缀；不得放进 `02_art/final/`，不得标注为“最终资产”。

### A3. 风格锚点评审自评

写 `02_art/moodboard/style-review.md`：对每张 `ai-draft_` 按 `visual-direction.md` §8 四项（色板 / 光线 / 质感 / 禁止项）逐项打勾或打叉；并给出人工重绘阶段（Phase B）的 3 条“最需要注意的坑”。

### A4. manifest 待合并行

写 `02_art/moodboard/manifest-addendum.md`：表格，每张图一行，格式对齐 `00_docs/asset-manifest.md`（编号从 `NA-68` 起顺序编号（当前 `asset-manifest.md` 最大为 NA-67），避免与现有 NA 冲突；字段：`| NA-6x | 02_art/moodboard/ai-draft_xxx.png | 说明（AI 辅助 · 情绪板草稿 · 需人工重绘） | size | sha256 |`），并在文首写明“待主 Agent 合入 `00_docs/asset-manifest.md`，合入后由 `04_engine/tools/verify_assets.py` 校验”。

### A5. 回报（给主 Agent 的最终消息）

- 产出文件绝对路径列表（每个文件附 `env_id`）。
- 每张图：资产编号 / 一句话评价（可用 / 仅参考 / 需重跑）/ 发现的问题。
- 未完成项与原因；对 Phase B（风格锚点：2 张背景 + 2 张立绘的人工重绘 / 3D 转 2D 试验）的建议与工作量估计。
- 明确声明：所有图片均为 AI 辅助草稿，未当作最终资产。

---

## 4. 验收清单（主 Agent 复核用）

- [ ] `02_art/moodboard/` 下每张图均有 `ai-draft_` 前缀，且 README 中有对应条目、提示词全文与“AI 辅助 / 不得作为最终资产”标注
- [ ] 未出现 `02_art/final/`，未改 `01_narrative/`、`04_engine/`、`00_docs/`
- [ ] 色板与禁止项在 `style-review.md` 中逐项核对；至少 5 张达到“可用于团队讨论构图”的质量
- [ ] `manifest-addendum.md` 的 size / sha256 与实际文件一致（可用 `shasum -a 256`、`stat -f%z` 或 python 生成）
- [ ] 回报里带绝对路径 + `env_id`，未完成项如实说明

---

## 5. 下一步路线（不在本轮执行，供规划）

1. **Phase B 风格锚点**：按 `visual-direction.md` §8，先做 2 张背景（BG-01 晨 + BG-08 裁缝铺内）+ 2 张立绘（沈青 + 林秀兰）的**人工重绘 / 3D 转 2D 试验稿**，由项目总监评审两轮通过后再批量。
2. **Phase C 批量**：BG 15 地点（约 20 张变体）→ CG 5 张 → 立绘 4 角色（约 22 张）→ 结局卡（复用 CG 裁切）。
3. **授权**：摄影参考图只用可商用授权来源（记录到 `08_legal/`）；字体 OFL / 可商用授权在 Phase 7 核实。
4. **大文件**：PSD / 分层源文件 / 未压缩图放本机外部目录 `~/LowWaterAssets/`，不进 Git 主库；游戏内只放优化后的 PNG / WebP。

| 版本 | 日期 | 变更 |
|---|---|---|
| v1.0 | 2026-12-19 | 初始版本（D-044） |