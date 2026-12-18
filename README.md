# 低水位（low-water）

互动叙事 / 视觉小说向项目。主题：精神疾病作为角色处境的一部分，探讨“共存”而非“治愈/战胜”。

## 当前阶段

**Phase 0 – Phase 6 已完成。停在 Phase 6 阶段门，等待用户确认四个关键决策（D-101 引擎选型 / D-102 美术风格 / D-103 结局数量 / D-104 是否命名疾病），确认后才进入 Phase 7 实际开发。**

- 尚未写任何正式引擎代码（`04_engine/` 仅 `.gitkeep`）；尚未 git init / 配置 LFS（Phase 7 第一步）。
- 尚未产出任何最终美术 / 音频资产；所有美术与音频内容为方向文档与需求。
- 2026-12-19：Phase 0 已经用户确认（“Phase0没问题”）。

## 目录地图

| 目录 | 用途 | 当前内容 |
|---|---|---|
| `00_docs/` | 立项、项目宪法、伦理边界、决策记录、规格 | `project-charter.md`、`ethics-guidelines.md`、`content-warning-plan.md`（v0.2）、`mechanism-spec.md`、`accessibility-spec.md`、`production-plan.md`、`asset-manifest.md`、`engine-spec.md`、`prototype-brief.md`、`decision-log.md` |
| `01_narrative/` | 世界观、角色、关系线、四幕大纲、分支表、结局表、示例场景 | `world-bible.md`、`characters.md`、`relationship-lines.md`、`four-act-outline.md`、`branch-map.md`、`endings.md`、`sample-scene.md` |
| `01_narrative/ink/` | ink 正式叙事脚本与编译产物 | `sample-scene.ink` → `sample-scene.json`（示例场景 1-03） |
| `01_narrative/prototypes/` | Twine 叙事沙盒（不进引擎工程） | `low-water-sandbox.twee` → `low-water-sandbox.html`（Harlowe 3，可直接用浏览器打开试玩） |
| `02_art/` | 视觉方向、角色设定、场景/CG/UI 需求 | `visual-direction.md`（风格锚点前无最终资产） |
| `03_audio/` | BGM / 环境音 / 音效需求 | `audio-plan.md`（无音频文件） |
| `04_engine/` | 引擎工程与正式代码（**Phase 7 经用户确认后才开始**） | 仅 `.gitkeep` |
| `05_builds/` | 构建产物（不入 Git） | 仅 `.gitkeep` |
| `06_reference/` | 竞品拆解、参考 | `competitor-analysis.md` |
| `07_playtest/` | 试玩计划、问卷、模板 | `playtest-plan.md`、`playtest-questionnaire.md`、`round-TEMPLATE.md` |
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
- ⏳ Phase 7 实际开发启动（确认后）：LFS 配置 → V-01 spike → 最小循环 → 内容警告/跳过 → 资产导入校验 → 构建与验收

## 本机工具（预装，不构成选型结论）

git 2.54.0 / git-lfs 3.8.1 / Python 3.14.7 / Node v22.23.2 / .NET SDK 11.0.101 / Godot 4.8 / Ren'Py 8.6.2 SDK（`~/Applications/renpy-8.6.2-sdk/`）/ tweego 2.1.1（`~/Applications/tweego/`）/ inkjs（`~/Applications/inkjs/`，含 `compile-ink.mjs`、`test-play.mjs`、`check-vars.mjs`）。inklecate 未安装完成（inkjs 已可替代编译）。