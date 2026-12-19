# 《低水位》Phase B 首批 · AI 辅助稿交付包

> # ⚠️ AI 辅助稿（非人工重绘终稿）
> **未通过人工终验收 ｜ 不得进入 `02_art/final/` ｜ 不得作为运行期资产**
> 本批内容仅用于评审 / 占位 / 给人工画师作参照；最终资产必须人工重绘或正式 3D 重建后人工绘制。

| 字段 | 内容 |
|---|---|
| 批次 | Phase B 首批：WP-B1 BG-08a 秀兰裁缝铺·内（开门）、WP-B2 沈青立绘 2 表情、WP-B0 素体 / 光照模板 |
| 日期 | 2026-12-19 |
| 任务书 | `02_art/phase-b-brief.md` v1.0（§2 / §3 / §4 / §6.2 / §7.2） |
| 性质 | AI 辅助稿（seedream_5.5 生成 + 纯标准库程序化合成 / 抠底 / 对齐 / 分层） |
| 边界 | 未使用情绪板 AI 草稿作垫图或局部重绘源；未使用真实人物肖像；未模仿受版权保护风格 |

---

## 1. 交付清单

### 1.1 仓库内（`02_art/phase-b-deliverables/`，可进 Git 评审，**不进 `final/`**）

| 文件 | 规格 | 说明 |
|---|---|---|
| `bg/bg_08_tailor_open_ai-assisted_1920x1080.png` | 1920×1080 PNG-24，sRGB，无字无水印 | BG-08a 导入版（AI 辅助稿） |
| `characters/ch_shenqing_warm_ai-assisted_900x1350.png` | 900×1350 PNG-32 透明底 | 沈青·温和笑 |
| `characters/ch_shenqing_worried_ai-assisted_900x1350.png` | 900×1350 PNG-32 透明底 | 沈青·着急 / 压低声音 |
| `characters/ch_shenqing_base_ai-assisted_900x1350.png` | 900×1350 PNG-32 透明底 | 内部模板用底稿，**不进游戏** |
| `labeled_preview/` | 同上 4 张的压字副本 | 右下角压“AI 辅助稿（非人工重绘终稿）”；主交付图本身保持干净。角色预览稿已压到旧墙白 `#E6E1D6` 评审底色（RGB 副本，不保留透明通道）；BG 预览为 RGB。 |
| `README.md` / `self-check.md` / `palette-check.md` / `ai-use-statement.md` / `open-questions.md` | 元文档 | 自检、色板核对、AI 使用声明、待确认项 |
| `sha256-manifest.txt` / `sha256-manifest.json` | 全量文件清单 | 文件名、字节数、SHA-256 |
| 各目录 `LABEL.txt` | 标签 | 首行即“AI 辅助稿（非人工重绘终稿）” |

### 1.2 仓库外（`~/LowWaterAssets/phase-b/`，**不进 Git**）

| 路径 | 内容 |
|---|---|
| `bg_08_tailor_open/bg_08_tailor_open.psd` | 2560×1440 分层 PSD（L0_base / L1_back / L2_mid / L3_props / L4_light / L5_fx / L6_text_guide，L6 默认隐藏空白） |
| `bg_08_tailor_open/bg_08_tailor_open_ai-assisted_2560x1440.png` | 2560×1440 存档 PNG |
| `bg_08_tailor_open/raw_ai_draft_bg08_open.png` | 未处理 AI 原始草稿（留档，不作资产） |
| `bg_08_tailor_open/palette-stats.json` | BG 九色像素统计实测数据 |
| `ch_shenqing/ch_shenqing.psd` | 1200×1800 分层 PSD（S0_guides / S1_body / S2_clothes / S3_hair / S4_face_base / S5_face_warm / S5_face_worried / S6_light / S7_fx，S0 默认隐藏） |
| `ch_shenqing/ch_shenqing_warm_ai-assisted_1200x1800.png` | 源尺寸存档 PNG（温和笑） |
| `ch_shenqing/ch_shenqing_worried_ai-assisted_1200x1800.png` | 源尺寸存档 PNG（着急） |
| `ch_shenqing/ch_shenqing_base_ai-assisted_1200x1800.png` | 源尺寸底稿 |
| `ch_shenqing/raw_ai_draft_shenqing_warm.png` / `..._worried.png` | 未处理 AI 原始草稿（留档，不作资产） |
| `ch_shenqing/alignment-evidence.json` | 两表情像素对齐实测证据（遮罩范围、遮罩外 diff=0） |
| `ch_shenqing/palette-stats-char.json` | 沈青九色像素统计实测数据 |
| `ch_shenqing/rig/shenqing_blockout.obj` | 轻量比例素体（块面人形，**非专业 3D 工程**） |
| `ch_shenqing/rig/shenqing_blockout_wireframe_1200x1800.png` | 定机位线框截图 |
| `ch_shenqing/rig/shenqing_proportion_guides_1200x1800.png` | 头身比例 / 安全框线稿 |
| `ch_shenqing/rig/shenqing_rig_spec.json` | 比例 / 机位 / 安全框参数 |
| `ch_shenqing/rig/lighting-template.md` | 主光 / 反光 / 阴影 / 描线 / 颗粒模板（四角色复用） |
| `_tools/` | 本批管线脚本与最小 PSD/PNG 写入器（纯 Python 标准库 + Swift 标签渲染） |

## 2. 查看方式

- **看画面**：直接打开仓库内 `bg/`、`characters/` 的 PNG；主图干净无字。
- **看标签副本**：`labeled_preview/` 内为右下角压字版本，用于确认标注到位。
- **看分层**：外部 PSD 用 Photoshop / GIMP / Affinity 打开（本批 PSD 由最小写入器生成，未在商业软件中终验；见 `self-check.md`）。
- **看素体**：`rig/shenqing_blockout.obj` 可用 Blender / 任意 OBJ 查看器打开；线框 PNG 为定机位正射投影截图。

## 3. 与任务书规格的主要差异（摘要）

完整逐条核对见 `self-check.md`，色板实测见 `palette-check.md`。

1. **BG 导入版体积 3.04 MB**，超过任务书 ≤2 MB 目标：本机无 pngquant / oxipng；未做破坏性降色，笔触保留；终稿人工重绘后需重新导出并核对体积。
2. **PSD 分层为 AI 单图合成近似分层**：L1/L2/L3、S1/S2/S3/S4 目前复制整图，并非按物件 / 服装 / 头发真正分离；L4_light、L5_fx 为程序化叠层；人工画师需按任务书 §2.4 / §3.4 重建分层。
3. **沈青脸部椭圆边缘存在两稿肤色 / 笔触轻微接缝**（右侧脸颊 / 下颌）；遮罩外已强制像素对齐（diff=0），接缝在遮罩内部，需人工重绘融合。
4. **素体为纯 Python 块面比例模型**，非专业三维工程；头身比、关节、手部均为示意，待 Blender 正式重建。
5. 划粉、线轴等小物件在 AI 稿中偏弱 / 不清晰；详见 self-check 对应条目。

## 4. 伦理与合规自查

- 沈青未画成反派 / 控制狂 / 刻薄脸 / 教导主任式表情；两表情幅度克制。
- 无病名、症状展板、血迹、自伤元素；BG 无伪字 / 乱码 / 招牌文字。
- 未使用真实人物肖像；未指名或模仿在世艺术家 / 受版权保护作品风格。
- 本批 AI 稿**不得**进入 `02_art/final/`；是否接受其作为临时评审 / 占位稿，待项目总监与用户确认（见 `open-questions.md`）。

---

## 附记（D-056，2026-12-19，主 Agent 追加，不改写子 Agent 原文）

- 用户已确认：“项目短期内是不会有人工画师的了，先采用这份吧。”因此本交付包的清洁版 **NA-100（BG-08a）、NA-102（沈青 warm）、NA-103（沈青 worried）** 已作为**临时首版运行期美术**接入 `04_engine/renpy/low-water/game/images/`（引擎内副本 NA-96～NA-98，与清洁版逐字节一致，见 `asset-manifest.md` v0.15 §1.3 / §1.4）。
- 本节附记取代上文 §4 中“待项目总监与用户确认”的状态：**已获用户批准作临时首版运行期资产**；但性质仍是 **AI 辅助稿 · 非人工重绘终稿 · 待人工重绘替换**，不得称终稿、不得进入 `02_art/final/`。
- 运行期 `worried` 采用最初验收的清洁版（`sha256 be3fd894…`，1,437,746 B），未采用后续 PSD 排查时重导出的带明显脸部光晕版本；`sha256-manifest.txt/.json` 与之对应。
- 已知缺陷（不阻塞首版试玩）：`worried` 脸部椭圆遮罩边缘在透明底原图可见轻微肤色接缝（1280×720 运行缩放下已不明显）；BG/PSD 的 PARTIAL 项与 PSD 写入器问题见 `self-check.md` / `open-questions.md`，均留待人工重绘时修复。
