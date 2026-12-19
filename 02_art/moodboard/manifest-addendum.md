# 《低水位》资产清单待合并行（Phase A 情绪板 AI 草稿 · NA-68 ～ NA-77）

> **【主 Agent 合入备注 2026-12-19】** 本文件已合入 `00_docs/asset-manifest.md` §1.2；因 NA-68～NA-70 已被 3-04《关着的门》（D-044）登记，合入时编号顺延为 **NA-71 ～ NA-80**（同序：bg08_closed=NA-71 … sp_xu-ye=NA-80），hash / 大小不变。

> **待主 Agent 合入 `00_docs/asset-manifest.md`，合入后由 `04_engine/tools/verify_assets.py` 校验。**
>
> - 本文件由美术子 Agent 产出（Phase A，2026-12-19，环境 `client:1044603:2319289411973820`）。依 `02_art/art-agent-brief.md` §1 硬边界，**未直接改动 `00_docs/asset-manifest.md`**。
> - 编号从 **NA-68** 起顺序编号（当前 `asset-manifest.md` 最大为 NA-67），避免与现有 NA 冲突。
> - 全部 10 行均为 **AI 辅助 · 情绪板草稿 · 需人工重绘**，**不得作为最终游戏资产**。
> - 文件路径相对于仓库根目录 `low-water-game/`；大小与 SHA-256 在 2026-12-19 用 `stat -f%z` 与 `shasum -a 256` 实测。

---

## 1. 建议合入位置

1. 在 `00_docs/asset-manifest.md` **第 1 节**（`## 1. 已存在的资产（叙事与原型）`）末尾、现有 `### 1.1 Phase 7.2 正式脚本…` 登记表之后，新增一个小节 `### 1.2 Phase A 情绪板 AI 草稿（NA-68 ～ NA-77；非最终资产）`，粘贴下方第 2 节的表格（表头与第 1 节一致，`verify_assets.py` 可直接解析：反引号路径 + 反引号 64 位 hash + 纯数字大小）。
2. 把第 2.6 节 `MB-01 ~` 行状态由“未产出”改为“**已产出 10 张 AI 草稿（NA-68～NA-77，见 1.2 节）；非最终资产**”。
3. 更新清单头部“版本 / 状态”与文末变更记录（例：`v0.9 | 2026-12-19 | Phase A 情绪板 AI 草稿：新增 NA-68～NA-77（10 张，AI 辅助 · 情绪板草稿 · 需人工重绘）；2.6 MB-01 状态更新；verify_assets 校验通过`）。

## 2. 可直接粘贴进 `00_docs/asset-manifest.md` 的表格（7 列，与第 1 节格式一致）

| ID | 类型 | 路径 | 大小（bytes） | SHA-256 | 来源 / 作者 | 授权 |
|---|---|---|---|---|---|---|
| NA-68 | 情绪板 AI 草稿（BG-08 秀兰裁缝铺内 · 关门变体） | `02_art/moodboard/ai-draft_bg08_closed.png` | 3,871,783 | `196ca7b8ba8a7e6e6f05040b78b4443bcb77c6d6add4c3af059fea26bb0b1db6` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-69 | 情绪板 AI 草稿（CG-04《关着的门》） | `02_art/moodboard/ai-draft_cg04_closed-door.png` | 3,854,067 | `4210f4c5aa449775e3983b6744e2c9092050258361fb93cb503d9d3db72102cf` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-70 | 情绪板 AI 草稿（BG-07 堤下街） | `02_art/moodboard/ai-draft_bg07_dike-street.png` | 4,011,143 | `70b5caa0ee6faf288d362c4d9bc42edda1885b299865db2454377456cb4834b6` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-71 | 情绪板 AI 草稿（BG-01 安澜堤 · 水位标尺 · 晨） | `02_art/moodboard/ai-draft_bg01_gauge-morning.png` | 3,693,065 | `12fa3624c3b95b827bc7a32f3e20d018042132bec658f4db71553eed9efc335c` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-72 | 情绪板 AI 草稿（BG-08 秀兰裁缝铺内 · 开门） | `02_art/moodboard/ai-draft_bg08_open.png` | 3,576,652 | `bc703d5d31d7cb274611524f0cb096662c7249f51b7918fc4f19b62325111b57` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-73 | 情绪板 AI 草稿（CG-03《四天》） | `02_art/moodboard/ai-draft_cg03_four-days.png` | 3,242,201 | `02f9739c614494f8640f139bd0cdb3bb06d0b60bb19c88f76f77e7e7540f1504` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-74 | 情绪板 AI 草稿（林秀兰立绘 brief · 半身） | `02_art/moodboard/ai-draft_sp_lin.png` | 3,480,100 | `257ed4394ef75480fab3a5af4fe577d2d79be0bc8ecf5067a2b7e82b43d17204` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-75 | 情绪板 AI 草稿（沈禾立绘 brief · 半身） | `02_art/moodboard/ai-draft_sp_shen-he.png` | 2,733,453 | `a5a9b7f528516abd7e11d7fc4c29fb9fa2664eb9117e526e9ab261d3b8b7d526` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-76 | 情绪板 AI 草稿（沈青立绘 brief · 半身） | `02_art/moodboard/ai-draft_sp_shen-qing.png` | 3,376,387 | `8a52c82da8e50b4c52714ef17e6ba4f94180909876af75df2fbf1cfb26a2df0d` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |
| NA-77 | 情绪板 AI 草稿（许野立绘 brief · 半身） | `02_art/moodboard/ai-draft_sp_xu-ye.png` | 3,393,570 | `806c94a385904a4e44e18ad9d68962115d7ff39ddbce0a49b0bd520d2190dd44` | image_gen（seedream_5.5）· 2026-12-19 · AI 辅助 · 情绪板草稿 · 需人工重绘 | 项目内部情绪板使用；AI 辅助草稿，不得作为最终游戏资产 |

> 上表每行恰好包含 1 个反引号路径（存在）+ 1 个反引号 64 位 hash + 1 个数字大小，满足 `04_engine/tools/verify_assets.py` 的解析规则。
> **注意**：不要把下方第 3 节的简表（路径未加反引号）一起粘进 `asset-manifest.md`——若某行只有反引号路径而没有 hash，校验脚本会判 FAIL。

## 3. 任务书格式的 5 列简表（仅作索引，勿并入 manifest）

| NA | 路径 | 说明 | 大小（bytes） | SHA-256 |
|---|---|---|---|---|
| NA-68 | 02_art/moodboard/ai-draft_bg08_closed.png | BG-08 秀兰裁缝铺内 · 关门变体 — AI 辅助 · 情绪板草稿 · 需人工重绘 | 3,871,783 | 196ca7b8ba8a7e6e6f05040b78b4443bcb77c6d6add4c3af059fea26bb0b1db6 |
| NA-69 | 02_art/moodboard/ai-draft_cg04_closed-door.png | CG-04《关着的门》 — AI 辅助 · 情绪板草稿 · 需人工重绘 | 3,854,067 | 4210f4c5aa449775e3983b6744e2c9092050258361fb93cb503d9d3db72102cf |
| NA-70 | 02_art/moodboard/ai-draft_bg07_dike-street.png | BG-07 堤下街 — AI 辅助 · 情绪板草稿 · 需人工重绘 | 4,011,143 | 70b5caa0ee6faf288d362c4d9bc42edda1885b299865db2454377456cb4834b6 |
| NA-71 | 02_art/moodboard/ai-draft_bg01_gauge-morning.png | BG-01 安澜堤（水位标尺 · 晨） — AI 辅助 · 情绪板草稿 · 需人工重绘 | 3,693,065 | 12fa3624c3b95b827bc7a32f3e20d018042132bec658f4db71553eed9efc335c |
| NA-72 | 02_art/moodboard/ai-draft_bg08_open.png | BG-08 秀兰裁缝铺内 · 开门 — AI 辅助 · 情绪板草稿 · 需人工重绘 | 3,576,652 | bc703d5d31d7cb274611524f0cb096662c7249f51b7918fc4f19b62325111b57 |
| NA-73 | 02_art/moodboard/ai-draft_cg03_four-days.png | CG-03《四天》 — AI 辅助 · 情绪板草稿 · 需人工重绘 | 3,242,201 | 02f9739c614494f8640f139bd0cdb3bb06d0b60bb19c88f76f77e7e7540f1504 |
| NA-74 | 02_art/moodboard/ai-draft_sp_lin.png | 林秀兰立绘 brief — AI 辅助 · 情绪板草稿 · 需人工重绘 | 3,480,100 | 257ed4394ef75480fab3a5af4fe577d2d79be0bc8ecf5067a2b7e82b43d17204 |
| NA-75 | 02_art/moodboard/ai-draft_sp_shen-he.png | 沈禾立绘 brief — AI 辅助 · 情绪板草稿 · 需人工重绘 | 2,733,453 | a5a9b7f528516abd7e11d7fc4c29fb9fa2664eb9117e526e9ab261d3b8b7d526 |
| NA-76 | 02_art/moodboard/ai-draft_sp_shen-qing.png | 沈青立绘 brief — AI 辅助 · 情绪板草稿 · 需人工重绘 | 3,376,387 | 8a52c82da8e50b4c52714ef17e6ba4f94180909876af75df2fbf1cfb26a2df0d |
| NA-77 | 02_art/moodboard/ai-draft_sp_xu-ye.png | 许野立绘 brief — AI 辅助 · 情绪板草稿 · 需人工重绘 | 3,393,570 | 806c94a385904a4e44e18ad9d68962115d7ff39ddbce0a49b0bd520d2190dd44 |

## 4. 合入后校验

```bash
cd low-water-game
python3 04_engine/tools/verify_assets.py          # 预期：新增 10 项 OK（NA-68～NA-77）
shasum -a 256 02_art/moodboard/ai-draft_*.png     # 人工抽查 hash
```

- 本文件表格的 hash 与 `README.md` §4 一致，均为 2026-12-19 实测。
- **提醒**：合入前在仓库根目录直接跑 `verify_assets.py` 有 7 项与本次无关的既有 FAIL（`sources.json` 与 act3 `3-01` / `3-02` 的 ink / JSON / 生成 rpy 在工作区已有改动、清单尚未同步），属主 Agent 当前在途工作的待办，与本文件无关；本子 Agent 未触碰。

| 版本 | 日期 | 变更 |
|---|---|---|
| v0.1 | 2026-12-19 | Phase A 初版：NA-68～NA-77 共 10 行（size + SHA-256 + AI 辅助标注） |