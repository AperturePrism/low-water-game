# 《低水位》音频替换调研（AI 全流程 Demo 版）

| 字段 | 内容 |
|---|---|
| 版本 | v1.1（D-060 全 AI 制作口径 + D-061 调研 + **D-063 R1 落地**） |
| 日期 | 2026-12-20 |
| 状态 | R1 ✅ 已完成：`04_engine/tools/audio_pipeline.py` 写入并处理 NA-94 / NA-95（真峰值 ≤ −3 dBFS、BGM 无缝 59.4 s、雨声 133.857 s 无缝平铺）；R2 / R3 待做 |
| 决策依据 | 用户 2026-12-19：“正式推进音频替换调研；demo 完全使用 AI 素材与 AI 制作，不考虑人工画师、配音、混音；后续打磨逐步替换 AI 素材” |
| 关联 | `03_audio/audio-plan.md` v0.5、`00_docs/asset-roadmap.md` v1.2、`00_docs/project-charter.md` v0.4 §11.4–§11.5、`00_docs/asset-manifest.md`、`00_docs/decision-log.md` D-060 / D-061 |

---

## 1. 结论（先看这一段）

1. **Demo 阶段的音频全部由 AI / 自动化生成，不设人工编曲、人工配音、人工混音岗位。** 当前运行期只有 2 条 AI 草稿（NA-94 BGM-A 60 s、NA-95 雨天 15.2 s），距 `audio-plan.md` 的“BGM 3 组 × 3 层 + 7 条无缝环境 + 24 条 SFX”还差得远；后续按“生成 → 分层/循环 → 自动响度 → Ren'Py 接入 → manifest 标注”的自动化管线逐步替换，**不把“等人工”当作前置条件**。
2. **工具推荐分两条腿**：
   - **主路径（demo 快速补齐）**：继续使用本环境已可用的云端生成工具（`text_to_music` / `text_to_audio_plus` / `audio_to_music` / `audio_to_audio_plus`）产出分轨方向草稿，再由本机 `ffmpeg` / Python 脚本自动做循环、分轨叠加、响度与真峰值处理。零安装、当天可出资产。
   - **质量路径（打磨替换）**：本机试点 **Mirli（原 Soundbox，MIT，本地运行，HTTP API + MCP + 多轨时间线）**；其模型目录含 Stable Audio 3.0 SFX / Small Music（Stability AI Community License，年收入 100 万美元以下免费商用、Small-Music 433M 最高 120 s 可 CPU 运行）、ACE-Step（MIT / Apache-2.0 口径待复核）、GPT-SoVITS（MIT）、CosyVoice 3（Apache-2.0）等。**本机为 Apple M1 Pro / 32 GB，无 CUDA、未装 torch/audiocraft**；公开资料对“已验证模型在 Mac 上的表现”说法不一，需先装后实测再决定是否转为主力。
   - **补充路径（确定性资产）**：UI 中性音（SFX-23/24）、环境底噪底层、淡入淡出与母带用 Python/ffmpeg 程序化合成与处理，**无模型授权风险、可复现、天然无缝**；在 manifest 中标注“程序化生成（自动化管线）”，不冒充生成式模型产物。
3. **当前草稿的实测问题（必须修）**：NA-82/94 true peak **−1.5 dBFS**，NA-83/95 **−0.8 / −0.7 dBFS**，均超过 `audio-plan.md` §7 的 **≤ −3 dBFS** 目标；NA-95 仅 15.2 s、未做无缝验证；NA-94 是 L1+L2 单轨混音，`maintenance` 缓降会错降到整轨。替换第一阶段先解决这三件事。
4. **不改伦理红线**：任何音频均不得出现心跳、耳鸣、尖啸、低频轰鸣、玻璃碎、急促弦乐、“发病”音效、惩罚性静音；3-08 / 3-09 只保留极低环境或静默；语音只做 1–2 条道具级（电话 / 语音留言）且只用合成音色，不克隆真实人物或试玩者声音。

---

## 2. 现状盘点与实测（2026-12-19）

### 2.1 已有文件

| 资产 | 文件 | 规格 | 时长 | 集成响度 | 真峰值 | 结论 |
|---|---|---|---|---:|---:|---|
| NA-82 | `03_audio/drafts/ai-draft_bgm_dike_base.m4a` | AAC 44.1 kHz 立体声 194 kbps | 60.000 s | −19.6 LUFS（LRA 15.0） | −1.5 dBFS | 方向可用；L1+L2 单轨、真峰值超标 |
| NA-83 | `03_audio/drafts/ai-draft_amb_rain.wav` | PCM s16le 44.1 kHz 立体声 | 15.223 s | −22.1 LUFS（LRA 0.6） | −0.8 dBFS | 时长不足 120 s、未做无缝、峰值超标 |
| NA-94 | `game/audio/drafts/bgm_dike_a_draft.mp3` | MP3 44.1 kHz 立体声 134 kbps | 60.000 s | −19.6 LUFS | −1.5 dBFS | 同上（由 NA-82 转码） |
| NA-95 | `game/audio/drafts/amb_rain_draft.mp3` | MP3 44.1 kHz 立体声 164 kbps | 15.223 s | −22.1 LUFS | −0.7 dBFS | 同上（由 NA-83 转码） |

> 测量命令：`ffmpeg -i <file> -af ebur128=peak=true -f null -`（EBU R128）。`audio-plan.md` §7 的目标是 BGM 整混 −20 LUFS ±1.5、真峰值 ≤ −3 dBFS。

### 2.2 本机能力实测

| 项 | 结果 | 影响 |
|---|---|---|
| 硬件 | Apple M1 Pro / 32 GB / macOS 27.3（无 NVIDIA CUDA） | 本地模型走 CPU / Metal / MLX；Mirli 公开资料有 Apple Silicon 安装包，但需实测 |
| ffmpeg | 存在（`/opt/homebrew/bin/ffmpeg`） | 可做转码、循环拼接、`loudnorm`、`ebur128`、淡入淡出、分轨叠加 |
| 可用编码器 | `aac`、`aac_at`、`flac`、`libmp3lame`、`libopus`；**无 `libvorbis`** | 与 `audio-plan.md` §7 的 OGG Vorbis 目标不一致：现状用 MP3；建议下一阶段优先实测 Ren'Py 8.6.2 对 `.opus` 的支持，或继续 MP3（并在计划中登记偏差） |
| Python 音频库 | 未安装 `torch` / `audiocraft`；系统 Python 可用标准库 | 本地生成模型需另装环境；程序化合成（wave / numpy）零依赖可起步（numpy 需确认） |
| 可用云端生成工具 | `text_to_music`、`audio_to_music`、`text_to_audio_plus`、`audio_to_audio_plus`（NA-82 / NA-83 即由此产出） | 立即可用；无法保证导出分轨 / 原生无缝循环，需要脚本二次加工 |
| 叙事引擎 | Ren'Py 8.6.2，已注册 `bgm_l1` / `bgm_l2` / `bgm_l3` / `amb` / `sfx_daily` 通道 | 接入只改 `systems/audio_layers.rpy` 与 manifest；不需要人工混音 |

---

## 3. 候选工具 / 模型对比

> 下列公开资料来自 2026-12-19 检索；许可证与硬件要求以模型卡 / 安装时显示为准，进入正式替换前逐项记入 `08_legal/` 与 manifest。

| 选项 | 是什么 | 授权 | 本机适配 | 优点 | 风险 / 局限 | 建议 |
|---|---|---|---|---|---|---|
| **A. 本环境云端工具**（`text_to_music` 等） | 已在用的生成接口 | 按平台条款，产物用于本项目并标注 | 已跑通 | 零安装、中文提示友好、出 BGM / 环境 / 语音都快 | 不保证分轨与无缝；每次生成有随机性；长循环需拼接 | **Demo 主力：先补齐缺口** |
| **B. Mirli（原 Soundbox）** | MIT 开源本地桌面 + HTTP API + MCP + 多轨时间线；内置音效 / 音乐 / TTS / 变声 / 分轨 | 应用 MIT；**各模型权重各自授权**（Stable Audio 3.0 系列为 Stability AI Community License：年收入 100 万美元以下免费商用；ACE-Step 见下） | 有 macOS Apple Silicon 安装包（未签名）；M1 Pro 32 GB 可试；公开资料对 Mac 验证程度说法不一 | 本地离线、可批量 MCP 驱动、多轨导出与分轨、可固化版本与种子 | 需下载 GB 级权重；Mac 速度待实测；权重授权逐模型核对 | **质量路径：先做一次安装与生成 spike** |
| **B1. Stable Audio 3.0 Small-Music / Small-SFX** | Stability 开源权重，各 433M 参数；Small-Music 最长 120 s、CPU 可跑；支持 LoRA 微调 | Stability AI Community License（免费商用门槛 <100 万美元收入） | 官方说明 CPU 可推理、LoRA 训练支持 Apple Silicon（需按其文档） | 120 s 循环与音效较贴合分层 BGM / 环境；数据来源披露充分 | 许可门槛与条款需存档；本地需装运行时（Mirli 或 stable-audio-tools） | **BGM 分轨 / 环境首选候选** |
| **B2. ACE-Step（Turbo / 1.5）** | 开源音乐生成基础模型，支持歌词歌曲、延长、重绘、分轨 | 公开来源有 MIT 与 Apache-2.0 两种说法（PyPI 0.1 为 Apache-2.0；Mirli 目录标 ACE-Step 1.5 Turbo 为 MIT）——**启用前以模型卡为准** | 需本机/服务运行；按模型卡确认 | 支持 repaint / extend，适合改旋律层与段长 | 偏“歌曲”，极简氛围需强约束提示词；许可证口径需复核 | 备选（主做 BGM-B / L2 旋律层） |
| **C. 程序化 / 自动化合成（Python + ffmpeg）** | 噪声整形、滤波器、合成音、循环交叉淡化、响度母带 | 项目自有脚本；无第三方模型权重 | 本机直接运行 | 可复现、无版权争议、天然无缝、可精确满足峰值 / 响度；适合 UI 中性音与底噪 | 做不出有质感的乐器旋律与真实人声 | **底层 / UI / 母带必选** |
| **D. 本地 TTS（GPT-SoVITS / CosyVoice 3 等）** | 零样本 / 少样本中文语音合成 | 公开资料：GPT-SoVITS 代码与权重 MIT；CosyVoice 3 代码与权重 Apache-2.0（以官方仓库为准） | 需装 Python / 模型；M 系列 CPU 可跑但慢 | 仅需 1–2 条电话 / 留言道具音，可完全本地、合成音色 | 不要克隆真人；需试听防“播音腔”；环境成本高于两条语音的收益 | **语音备用；Demo 先用云端 TTS 出 1–2 条** |
| E. 人工编曲 / 自录 / 人工混音 | 原路线（D-049 R4） | — | — | — | 用户已明确 demo 阶段不做 | **不采用（D-060 废止其作为前置）** |

**推荐组合**：`A（云端快速生成草稿）+ C（程序化循环与自动母带）` 本周即可推进；`B + B1` 作为试点评估，若 M1 Pro 上生成 60–120 s 音频在可接受时间内且质量明显优于云端草稿，则切为打磨替换的主力。

---

## 4. AI 音频生产管线（无人工环节）

```text
提示词 / 参数（03_audio/prompts/*.json 或脚本内常量）
   ↓ 生成（A 云端 或 B Mirli/B1；记录工具、模型、日期、seed、原始文件 hash）
原始片段（~/LowWaterAssets/audio_src/，不进 Git）
   ↓ 程序化处理（04_engine/tools/audio_pipeline.py 或 ffmpeg）
   1) 裁切 / 拼接 / 头尾 50 ms 交叉淡化 → 目标 ≥ 90–120 s 无缝循环
   2) 分层（L1 / L2 / L3 分开生成或分离；绝不再做不可拆的单轨整曲）
   3) 自动响度：ebur128 测量 → 增益到目标 → alimiter 真峰值 ≤ −3 dBFS
   4) 导出：WAV 44.1 kHz/16-bit 源文件 + 引擎导入版（MP3 / OPUS，实测后定）
   ↓ manifest 登记（路径、字节、SHA-256、来源、模型、授权、标注）
   ↓ 导入 04_engine/.../game/audio/ + audio_layers.rpy / manifest 校验
   ↓ Ren'Py 试读试听 + 自动化（时长、文件存在、通道行为、关闭可通关）
```

### 4.1 每类音频的做法

| 类别 | 推荐生成方式 | 规格 | 自动化验收 |
|---|---|---|---|
| BGM-A / B / C 的 L1 底 | 云端 / Stable Audio Small-Music / 程序化噪声垫 | 60–120 s 无缝循环；低密度，留白 | 3 遍循环无接缝；−20 LUFS ±1.5；真峰值 ≤ −3 dBFS |
| L2 极简旋律 | 单独提示词（钢琴单音 / 电钢琴泛音；每分钟 1–2 个音）；独立文件 | 与 L1 等长、可叠加；`maintenance >= 4` 只降 L2（−3 dB，5 s） | 叠加试听不掩 L1；引擎单独回调 `bgm_l2`；不以任何方式显示数值 |
| L3 事件层 | 单独生成 4–10 s 短动机；不做高潮 | 8–10 s 渐入（如 BGM-C“有人来了”） | 手动触发测试；无胜利式/惊悚式和弦 |
| 环境循环 | 云端 / Stable Audio SFX / 程序化拼接 | ≥90 s（雨天 ≥120 s），头尾零交叉 / 50 ms 交叉淡化 | 循环接缝检测；场景切换 3–5 s 交叉淡化 |
| SFX | 程序化合成优先（UI 纸/木质感、翻页、按钮），其余云端 / Stable Audio SFX | ≤ 3 s，轻，无评价性 | 无突发大音量；禁用清单逐条扫描 |
| 道具语音（可选） | 云端 TTS 或 GPT-SoVITS / CosyVoice 3；只用合成音色 | 1–2 条（电话 / 留言），≤ 15 s | 不克隆真实人物；逐条标注；可单独关闭 |

### 4.2 ffmpeg 自动处理参考（将在下一阶段脚本化）

- 响度测量：`ffmpeg -i in.wav -af ebur128=peak=true -f null -`
- 两遍响度归一 + 真峰值限制：`loudnorm=I=-20:TP=-3:LRA=11:print_format=json` → 按测量值二次 `loudnorm` 或 `volume + alimiter=limit=-3dB`
- 无缝循环：`acrossfade=d=0.05:c1=tri:c2=tri` 或对尾部/头部各 50 ms 做等功率交叉；随后 3 遍拼接试听与波形边界检查
- 导出：`-c:a libmp3lame -b:a 160k`（现状）或实测通过后 `-c:a libopus -b:a 128k`；WAV 源文件留在 `~/LowWaterAssets/audio_src/`

---

## 5. 替换顺序与路线图

| 阶段 | 做什么 | 产出 | 验收 | 状态 |
|---|---|---|---|---|
| R0（已完成） | 2 条云端 AI 草稿接入 Ren'Py；SET-21 默认开启（D-055 / D-057） | NA-94 / NA-95 | 34→36 用例通过、可关闭通关 | ✅ |
| **R1（已完成）** | 自动处理 NA-82 / NA-83：增益 + 限幅到真峰值 ≤ −3 dBFS；NA-83 循环拼到 ≥120 s；**先把当前 2 条草稿修到不超峰值** | `audio_pipeline.py`（NA-117）+ 替换后的 NA-94 / NA-95 + `r1_report.json`（NA-118） | ebur128 复测达标（−20.3 / −22.3 LUFS，TP −3.4 / −3.1 dBFS）；采样级接缝检查通过（ratio 0.03 / 0.27）；全量测试 + 构建 | ✅ 2026-12-20（D-063） |
| R2 | 补齐 **BGM-C《低水位夜》**（3-08 之后 / 3-09 / 4-05 用）与 **AMB-01 江风与堤**、**AMB-04 洪闸巷夜**；至少 L1 底 + 独立 L2 两条分轨 | 新资产 3–5 条 | 分轨叠加；`maintenance` 只降 L2；3-08 / 3-09 静默规则 | ⏳ |
| R3 | Mirli 本机安装 spike：生成 1 条 60 s 环境循环 + 1 条 SFX，记录耗时、内存、质量、许可；决定是否作为主力 | spike 报告（追加到本文档 §7） | 能离线生成、可在 Ren'Py 播放、许可追溯 | ⏳ |
| R4 | 补齐 BGM-A / B 的分层与其余环境循环（AMB-02/03/05/07） | 资产表逐步填满 | 逐条 manifest + hash | ⏳ |
| R5 | SFX 24 条（UI 从中性音开始）+ 1–2 条道具语音（如需要） | 资产表 + 接入触发逻辑 | 禁用清单 0 命中；每条可单独关闭 | ⏳ |
| R6 | 全局自动母带 / 响度清单 / 设置默认音量；把 SET-21 从“草稿（AI 占位）”改名为“AI 生成音频（demo 版）”；后续替换逐条登记 | 定稿版 `audio_layers.rpy` + 文档 | 全部自动化验收 + 人工只做“听审”不做“制作” | ⏳ |

> **“逐步替换 AI 素材”的含义（D-060）**：R1–R6 每一轮都用新的 AI / 自动化产物替换旧 AI 草稿（同一 manifest ID 升版并记旧 hash），直到 demo 音频闭环；之后进入打磨期，再逐条替换为更高质量的 AI 或授权素材。**不以“等人工画师 / 配音 / 混音”为前提。**

---

## 6. 授权、标注与伦理（必须随每次替换同步）

1. **统一标注**：`AI 生成（工具/模型 + 日期）· demo 临时资产 · 后续打磨逐步替换`；不得写“完成配乐 / 终稿”。设置页的“音频草稿（AI 占位）”说明在 R6 时改为与全 AI 口径一致的表述。
2. **许可核对**：云端工具按平台条款；Mirli 应用 MIT，但**模型权重逐一核对**（Stable Audio 3.0 系列为 Stability AI Community License，商用门槛 <100 万美元收入；ACE-Step 许可口径先复核）。记录在 manifest 与 `08_legal/`（待建条目）。
3. **声音伦理红线**：`audio-plan.md` §1 禁忌清单不因 AI 生成而放宽；不得用 AI 模仿真实人物声音或试玩者声音；道具语音必须为合成音色并标注。
4. **不制造“数值可读性”**：L2 缓降只在 5 s 内 −3 dB，不得加提示音、不得在音量变化与任何 UI 反馈间建立可学习关联。
5. **试玩知情**：试玩版说明保持透明：“本试玩版美术与音频均为 AI 生成（demo 临时资产，后续逐步替换）”。（设置页文案在 D-060 同步更新时一并核对。）

---

## 7. 本轮完成的验证与未决问题

**已验证（实测）**

- 现有 4 个音频文件的时长 / 码率 / 通道 / 采样率 / 集成响度 / 真峰值（见 §2.1）。
- 本机 ffmpeg 编码器与 Python 环境（见 §2.2）。
- `audio_layers.rpy` 的通道结构已为 L1/L2/L3/amb/sfx 预留，当前只用了 `bgm_l2` 与 `amb`。

**R1 落地实测（2026-12-20，D-063）**

- 工具：`04_engine/tools/audio_pipeline.py`（纯标准库 + ffmpeg/ffprobe；子命令 `measure` / `process` / `r1`）；报告 `03_audio/drafts/r1_report.json`（NA-118）。
- 循环做法：无缝循环单位 = `body[0..T−d]` + `acrossfade(tail, head)`；雨声按需用 `-stream_loop` 平铺；母带做两遍 loudnorm（线性）+ 真峰值上限迭代收紧（首轮 ceiling −3.5 dBFS 即达标），libmp3lame VBR 导出；接缝做采样级边界跳变检查（boundary jump / 相邻差分 RMS）。
- **NA-94**（`game/audio/drafts/bgm_dike_a_draft.mp3`）：源 NA-82 m4a 60.0 s / −19.6 LUFS / TP −1.5 dBFS → 0.6 s 交叉淡化、59.400 s、−20.3 LUFS、TP −3.4 dBFS、1,127,817 B、sha256 `00877c7b…`；接缝 ratio 0.03（pass）。现挂在 `bgm_l2`（单轨占位，`maintenance >= 4` 缓降仍作用于整轨）。
- **NA-95**（`game/audio/drafts/amb_rain_draft.mp3`）：源 NA-83 wav 15.223 s / −22.1 LUFS / TP −0.8 dBFS → 0.35 s 交叉淡化单位 14.873 s ×9 = 133.857 s、−22.3 LUFS、TP −3.1 dBFS、2,428,262 B、sha256 `8a7cd586…`；接缝 ratio 0.27（pass）。
- **边界说明**：接缝检查目前是**采样级**接缝比值 + 平铺份数记录（BGM 1 份 / 雨声 9 份），不是 3 遍人工听感试听；MP3 编码器延迟 / 尾部补零在 Ren'Py 播放器层的实际循环接缝**待人工试听复核**（`audio_layers.rpy` 注释已标）。

**未决 / 待实测**

- MP3 播放器层循环接缝人工试听复核（R1 边界说明）；若可闻，R2 时评估 WAV / OGG 或循环点微调。
- Mirli 在本机（M1 Pro 32 GB）的安装、模型下载与生成速度、导出分轨 / 循环的实际可用性。
- Ren'Py 8.6.2 对 `.opus` 的播放兼容性；若通过，可替代 MP3 并同步修订 `audio-plan.md` §7 与 `.gitattributes`。
- Stable Audio 3.0 的 LoRA 微调是否值得（训练需要 Apple Silicon / CUDA 环境，成本待估）。
- 云端工具生成结果的再利用条款与保存期限（需在 `08_legal/` 留档）。

**下一步行动（按顺序）**

1. ~~写 `04_engine/tools/audio_pipeline.py`：循环拼接 + 响度归一 + 真峰值限制 + 3 遍循环检查；先用它修 NA-94 / NA-95（R1）。~~ **已完成（D-063，2026-12-20）**。
2. 用云端工具补 BGM-C《低水位夜》与 AMB-01（R2），分轨生成；并用同一工具做响度 / 真峰值 / 接缝验收。
3. 在本机试装 Mirli 做 R3 spike，结果追加到本文档 §7；若不可用则回到云端 + 程序化组合。
4. 每次替换按本文 §4 流程登记 manifest，并更新 `audio_layers.rpy` 与设置页说明。

---

## 8. 参考资料

- Mirli（原 Soundbox）官网：https://mirli.app/ ；MCP 目录摘要：https://unyly.org/mcp/soundbox
- Stability AI：Stable Audio 3.0 自托管与微调说明（Small-Music / Small-SFX 433M、CPU、最长 120 s）：https://stability-ai.squarespace.com/explainers/can-i-self-host-stable-audio-30-and-fine-tune-it-on-my-own-library ；Stable Audio Open Small（341M，Arm CPU）：https://stability.ai/news-updates/stability-ai-and-arm-release-stable-audio-open-small-enabling-real-world-deployment-for-on-device-audio-control
- ACE-Step PyPI（Apache-2.0 标注）：https://pypi.org/project/ace-step/
- GPT-SoVITS（MIT 标注，第三方汇总）：https://gpt-sovits.org/ ；CosyVoice 3 模型页：https://www.modelscope.cn/models/iic/CosyVoice-300M-SFT/summary
- 开源语音许可核对（2026-10 第三方汇总）：https://www.femaleswitch.com/directories/tpost/open-source-voice-cloning-tools
- 本机实测数据来源：`ffprobe` / `ffmpeg -af ebur128=peak=true`（2026-12-19，主 Agent）。

| 版本 | 日期 | 变更 |
|---|---|---|
| v1.0 | 2026-12-19 | D-060 / D-061 首版：全 AI 音频 demo 口径、候选工具对比、现有草稿实测、自动管线、R0–R6 替换顺序与未决问题 |