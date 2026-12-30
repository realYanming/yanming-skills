# 完整周期复盘样本（10 条脱敏发布台账 → 四维归因与调参）

本范例展示如何对两周内 10 条脱敏发布记录运行四维归因、拦截小样本误判，并输出可直接落到上游 Skill 的下周期调参建议。

## 1. 原始输入概览（两周脱敏 CSV 台账）

- **时间窗口**：`2026-12-01` 至 `2026-12-14`（全部已沉淀满 48 小时）
- **覆盖平台**：小红书（4 条）、X（4 条）、公众号（2 条）
- **缺失字段提示**：公众号与 X 条目未提供 `completion_rate`（仅短视频或支持该指标的记录填写），本次不跨平台比较完播率。

| 日期 | 平台 | 标题简写 | source_type | carrier | cover_layout | hook_type | views | likes | saves | comments | shares |
|---|---|---|---|---|---|---|---:|---:|---:|---:|---:|
| 12-01 | 小红书 | AI 界面 4 个廉价病灶 | opinion_thesis | card_3_4 | xhs_card | pain_correction | 4800 | 185 | 312 | 28 | 41 |
| 12-03 | 小红书 | 1 页纸 MVP 模板防返工 | tool_product | card_3_4 | xhs_card | real_numbers | 6200 | 240 | 496 | 35 | 68 |
| 12-05 | 小红书 | 某大厂新品发布速评 | trend_event | card_3_4 | title-and-person-hammer | pain_correction | 1900 | 32 | 28 | 6 | 5 |
| 12-08 | 小红书 | 60s 插件去重阴影演示 | tool_product | short_video | proof-compare-no-person | live_demo | 5400 | 210 | 265 | 24 | 52 |
| 12-02 | X | 6 个小工具开工前 20 分钟复盘 | tool_product | x_thread | editorial_landscape | real_numbers | 9200 | 290 | 410 | 42 | 85 |
| 12-06 | X | 某模型更新口径拆解 | trend_event | x_thread | none | pain_correction | 3400 | 55 | 48 | 14 | 12 |
| 12-10 | X | ClipCheck 插件首屏改前改后 | tool_product | x_thread | proof-compare-no-person | workflow_contrast | 11800 | 380 | 560 | 51 | 110 |
| 12-12 | X | 设计评审为何怕空话 | opinion_thesis | x_thread | none | pain_correction | 4100 | 95 | 115 | 19 | 21 |
| 12-04 | 公众号 | AI 写工具防返工完整实录 | tool_product | long_article | editorial_landscape | real_numbers | 2600 | 88 | 164 | 18 | 96 |
| 12-11 | 公众号 | 热点事件一周观察笔记 | trend_event | long_article | editorial_landscape | pain_correction | 1150 | 19 | 22 | 4 | 14 |

## 2. 四维聚合核心结果（由 `analyze_retro.py` 计算）

### 按选题来源（`source_type`）

| 分组 | 样本数 | 状态 | 浏览中位数 | 互动率均值 | 互动率中位数 | 收藏率均值 | 收藏率中位数 |
|---|---:|---|---:|---:|---:|---:|---:|
| `tool_product` | 5 | 达标 | 6200 | 11.23% | 10.20% | 5.68% | 4.91% |
| `trend_event` | 3 | 达标 | 1900 | 4.22% | 3.79% | 1.60% | 1.47% |
| `opinion_thesis` | 2 | 样本不足（<3） | 4450 | 8.94% | 8.94% | 4.65% | 4.65% |

### 按载体形态（`carrier`）

| 分组 | 样本数 | 状态 | 浏览中位数 | 互动率均值 | 互动率中位数 | 收藏率均值 | 收藏率中位数 |
|---|---:|---|---:|---:|---:|---:|---:|
| `x_thread` | 4 | 达标 | 6650 | 7.05% | 7.54% | 3.35% | 3.63% |
| `card_3_4` | 3 | 达标 | 4800 | 9.69% | 11.79% | 5.32% | 6.50% |
| `long_article` | 2 | 样本不足（<3） | 1875 | 9.60% | 9.60% | 4.11% | 4.11% |
| `short_video` | 1 | 样本不足（<3） | 5400 | 10.20% | 10.20% | 4.91% | 4.91% |

### 按封面构图与开头钩子关键观察

- **实测数字钩子（`real_numbers`，`count=3`，达标）**：收藏率中位数 `6.31%`，显著高于痛点纠偏（`pain_correction`，`count=5`，收藏率中位数 `1.91%`）。
- **无图纯文字帖（`cover_layout=none`，`count=2`，样本不足）**：虽未达 3 条门槛，但 2 条 X Thread 收藏率分别为 `1.41%` 与 `2.80%`，明显低于同平台带前后对比图或信息图的 2 条（`4.46%`、`4.75%`），值得下期补齐 1 条对照验证。
- **单条高表现拦截**：`workflow_contrast`（`count=1`）和 `short_video`（`count=1`）虽然单条数据亮眼，但均属于样本不足，只列入下周复测假设，不立刻定性。

## 3. 下周期 3 项可执行反哺动作

### 动作 1：继续加码（高确定性组合）
- 锁定 **`tool_product`（实测工具/实战复盘） + `real_numbers`（实测数字开头）** 组合作为下周主力，优先做「一鱼多吃」：小红书发 3:4 干货卡片（`xhs_card`），X 发带前后对比图或工程结构图的 Thread。

### 动作 2：暂停或降频（低效动作）
- 暂停「无本人实测证据、仅做速评」的 `trend_event` 选题（本周期 3 条跨平台全部垫底，收藏率中位数仅 `1.47%`）。热点类如无明确个人工作流对照，直接拦截不发。

### 动作 3：上游 Skill 具体调参建议
- **反哺 `yanming-hot-pick`**：下周主动把常青实战类选题占比维持在 70% 以上；`trend_event` 类晋升门槛临时从 `70` 提高到 `78`，且必须附带 1 组可见操作对比或具体数字。
- **反哺 `yanming-content-repurpose`**：为「工作流对比钩子（`workflow_contrast`）」与「60 秒演示短视频（`short_video`）」各安排 2 次复测，补齐 ≥ 3 条样本后再决定是否升为主载体。
- **反哺两套视觉 Skill**：X Thread 尽量不再裸发纯文字，默认配 1 张 `proof-compare-no-person` 前后对比图或 `editorial_landscape` 结构图；下期台账补充小红书点击率与短视频完播率两列。
