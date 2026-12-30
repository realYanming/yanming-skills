---
name: yanming-hot-pick
description: "Score, prioritize, and route content topic candidates into multi-platform publishing plans. Use when selecting daily or weekly creator topics from a candidate list, radar log, or idea inbox; deciding whether a trend, tool launch, or personal practice case is worth producing; choosing primary carrier formats (long-form article, 3:4 visual card, 45-60s short video, interactive demo) and repurposing plans; or generating title, cover, hook, and structure directions. 中文触发词：热点筛选、选题打分、候选池、排优先级、挑选题、值得做吗、一鱼多吃、载体路由、成片方向、标题封面开头怎么起。"
---

# Yanming Hot Pick

从热点候选、闪念记录或原创实战素材里，用固定打分卡挑出值得做的选题，确定来源分型与主载体，并给出可直接进入生产的标题、封面、开头和结构方向。

## 职责边界

- 只做：候选打分排序、常青/时效权重判定、来源三分型、一鱼多吃载体路由、3 条硬拦截核对、成片方向交接。
- 不做：抓取新闻源、起草母稿与多平台拆解（交 `yanming-content-repurpose`）、正文去 AI 味终审（交 `yanming-voice-zh`）、生成 3:4 流量封面图（交 `yanming-cover-system`）、生成长文封面或信息图（交 `yanming-editorial-visual-system`）。

## 输入约定（解耦优先）

1. 优先读取用户在对话中直接粘贴的候选列表，或用户明确指定的文件。
2. 若用户未提供文本，检查当前工作区是否存在 `media-studio/01-选题库/`：存在时自动读取 `每日雷达/` 下最新 `YYYY-MM-DD.md` 与 `闪念池.md`。
3. 未找到本地约定文件时，不报错，直接请用户粘贴 3–10 条候选或给出单个想评估的选题。

## 默认预设 / 可覆盖

用户可在对话中覆盖以下任意项；未指定时按默认值执行。

- **创作者定位**：12 年经验 UI/UX 设计师，聚焦 AI 工作流、产品判断与 Vibe Coding。
- **目标受众**：设计师、独立开发者、看重审美与效率工具的产品人。
- **默认阈值**：`PROMOTE_SCORE = 70`（A 档晋升）、`BACKUP_SCORE = 50`（50–69 进 B 档备选）、`HOT_WINDOW_HOURS = 72`、`SAME_TOPIC_GAP_HOURS = 72`、`SAME_TOOL_MAX_PER_MONTH = 3`。上述阈值与常青/时效占比均可直接采纳 `yanming-content-retro` 周期复盘给出的调参建议。

## 核心流程

开始评估前，按需读取 [references/scoring-and-routing.md](references/scoring-and-routing.md)（打分锚点与载体分流规则）与 [references/output-template.md](references/output-template.md)（结构化输出卡片）。

### 1. 判定权重模式并打分

先判断每条候选属于「时效热点」还是「常青/个人实战复盘」，再按 0–10 分加权求和（满分 100）：

| 维度 | 时效模式权重 | 常青/实战模式权重 |
|---|---:|---:|
| ① 定位契合度 | 25% | 25% |
| ② 受众痛点锐度 | 20% | 20% |
| ③ 时效窗口 | 15% | 0%（豁免） |
| ④ 竞争差异化 | 20% | 28%（+8%） |
| ⑤ 可制作性 / 证据 | 20% | 27%（+7%） |

- 评估非热点类的原创实战复盘、工作流拆解或方法论时，自动启用常青权重，避免好选题因无时效被误杀。
- 热度只是入场券，不是决策依据。定位不贴或拿不出个人判断，再热也不晋升。

### 2. 来源三分型 + 一鱼多吃载体路由

为晋升与备选条目同时判定两项标签：

1. **来源类型（`source_type`）**：
   - `trend_event`（趋势/事件）：靠口径纠正与个人判断立价值。
   - `tool_product`（工具/产品）：靠真实痛点场景与可见操作证据立价值。
   - `opinion_thesis`（观点/判断）：靠反直觉判断与具体案例立价值。
2. **主载体路由（`primary_carrier`）与一鱼多吃判断**：
   - **公众号 / X 长文**：逻辑链长、需要数据/机制拆解或方法论沉淀。
   - **3:4 小红书 / 公众号贴图**：适合 3–5 组清晰对比、结构卡片或速览结论。
   - **45–60 秒短视频**：有强视觉反差、单点误读纠正或可演示操作结果。
   - **交互 Demo**：核心卖点需要亲手点按、动效质感或真实运行体感知。
   - 仅当母题具备可拆解的多层证据时，建议「一鱼多吃」并写出主载体 → 衍生载体顺序；单薄选题只做单载体，不硬拆。

### 3. 执行 3 条独立硬拦截

任一硬拦截未通过，不得放行至 A 档晋升（须明确标注拦截原因或修正条件）：

1. **真实性边界**：只用公开事实或本人真实项目证据；严禁将二手来源写成「亲测 / 内部消息」；明确区分官方事实与个人解读；不碰宏观金融与敏感红线。
2. **72h 同主题防撞**：核对近 72 小时已发/已排选题，避免同主题重复；同时提醒单工具每月不超过 `SAME_TOOL_MAX_PER_MONTH` 条。
3. **个人判断不可缺席**：每条晋升选题必须用一句话写清「我的判断是什么」；答不出来就是搬运，直接拦截。

## 交付输出与下游交接

严格按 [references/output-template.md](references/output-template.md) 输出固定三段：

1. **打分排序表**：标注权重模式、五维分、加权总分、判级与主载体。
2. **选中条目成片方向**：`source_type`、一鱼多吃拆法、标题方向、封面方向、0–3 秒/首段钩子、主体结构。
3. **3 条硬拦截核对与下游交接**：逐项确认拦截结果，并标注下游对应 Skill：
   - 写母稿、一鱼多吃拆解与防重复包装 → `yanming-content-repurpose`
   - 正文去 AI 味改写与红线扫描 → `yanming-voice-zh`
   - 3:4 信息流高点击流量封面 → `yanming-cover-system`
   - 长文封面、正文插图、3:4 干货贴图卡片 → `yanming-editorial-visual-system`
