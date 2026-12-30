---
name: yanming-content-retro
description: "Audit published creator performance data across X, WeChat, Xiaohongshu, Douyin, and Channels using 4-dimension attribution (source_type, carrier, cover_layout, hook_type) with small-sample guards and analyze_retro.py. Turns real publishing logs into next-cycle topic, carrier, cover, and yanming-hot-pick weight adjustments. 中文触发词：内容复盘、数据复盘、发布复盘、运营复盘、爆款归因、四维归因、策略反哺、选题调参、复盘报告、分析CSV台账。"
---

# Yanming Content Retro

用真实发布数据给自媒体运营 6 环做周期复盘与策略反哺。通过「选题来源 × 载体形态 × 封面构图 × 开头钩子」四维归因和小样本防误判闸门，把零散后台数字变成下周期可执行的加码、止损与调参动作。

## 职责边界

- **只做**：发布台账清洗对齐、跨平台指标归一化、四维交叉归因统计、小样本偶然波动拦截、下周期 3 项具体动作与上游参数反哺建议。
- **不做**：抓取平台后台数据、直接给新选题打分（调参反哺回 `yanming-hot-pick`）、重写正文或润色文案（交 `yanming-content-repurpose` / `yanming-voice-zh`）、出图改封面（交 `yanming-cover-system` / `yanming-editorial-visual-system`）。

## 输入约定（解耦优先）

1. 支持用户直接粘贴后台数据表、Markdown 列表，或指定本地 UTF-8 CSV 发布台账路径。
2. 推荐 CSV 字段：`date,platform,title,source_type,carrier,cover_layout,hook_type,views,likes,saves,comments,shares,completion_rate`；缺少部分可选列时仍可按已有字段分析，但必须在报告开头标明缺失列与时间窗口。
3. 严禁补造未提供的播放、点赞、收藏、完播率或互动数据；缺失字段一律记为「未提供」。

## 默认预设 / 可覆盖

- **复盘周期默认**：按周（7 天）或双周（14 天）滚动复盘，兼顾发帖后 48–72 小时数据沉淀。
- **小样本警戒线**：`MIN_SAMPLE = 3`。任一分组样本量 `< 3` 时强制标为「样本不足，仅供参考」，不得作为永久策略结论。
- **上游协同映射**：归因结果直接映射回 `yanming-hot-pick` 权重/阈值、`yanming-content-repurpose` 载体重心与两套视觉 Skill 的构图偏好。

## 按需读取参考资料

- 跨平台质量指标归一化、四维归因与小样本防误判框架：[references/attribution-framework.md](references/attribution-framework.md)
- 周期复盘报告标准模板：[templates/retro-report.md](templates/retro-report.md)
- 端到端完整范例（10 条脱敏发布台账 → 归因与调参建议）：[references/worked-example.md](references/worked-example.md)

## 核心 5 步工作流

### 第 1 步：清洗与对齐输入数据

先核对数据边界再做任何解读：

- 标清统计时间窗口、覆盖平台、总条目数与有效样本数。
- 对齐四维标签口径：`source_type`（`trend_event` / `tool_product` / `opinion_thesis`）、`carrier`（长文 / Thread / 3:4 贴图 / 短视频）、`cover_layout`（对应构图名或无图）、`hook_type`（痛点纠偏 / 实测数字 / 反差对比 / 直接演示）。
- 剔除发布未满 24 小时的未沉淀条目或单独标注，避免把冷启动阶段当成低表现。

### 第 2 步：口径归一化与小样本防误判

按 [references/attribution-framework.md](references/attribution-framework.md) 处理跨平台差异：

- **禁止跨平台裸比浏览量**：先在同平台内部比中位数与衍生比率（互动率、收藏率、完播率），再跨平台对比相对强弱。
- **优先看中位数再看均值**：单条偶然爆款会严重拉高均值，中位数更能反映稳定基本盘。
- **强制标注小样本**：分组样本量 `< 3` 一律打上「样本不足，仅供参考」标签；单个爆款只提炼 1 条「下周期复测假设」，不直接改写长期规则。

### 第 3 步：跑四维交叉归因

拿到 CSV 台账时，优先运行内置零依赖脚本产出客观聚合结果，再结合人工判断做解读：

```bash
# 人类可读 Markdown 统计报告
python3 scripts/analyze_retro.py path/to/publish-log.csv

# JSON 输出（便于 Agent 精确解析）并自定义小样本阈值
python3 scripts/analyze_retro.py path/to/publish-log.csv --min-sample 3 --json
```

逐维核对 `platform`、`source_type`、`carrier`、`cover_layout` 与 `hook_type` 的中位数浏览量、互动率、收藏率和完播率，找出稳定跑赢中位数的组合与持续低于基线的组合。

### 第 4 步：输出下周期 3 项可执行反哺动作

按 [templates/retro-report.md](templates/retro-report.md) 收敛出下周期明确调整，不堆泛泛感悟：

1. **继续加码（1–2 组）**：样本量达标且关键质量指标持续跑赢中位数的「来源 × 载体 × 封面/钩子」组合。
2. **暂停或降频（1–2 组）**：连续多条低于平台基线且投入产出比偏低的写法、构图或载体。
3. **上游 Skill 具体调参建议**：明确写出给 `yanming-hot-pick`（常青/时效比例、工具重复上限或分档门槛）、`yanming-content-repurpose`（主副载体优先级）与两套视觉 Skill（默认构图/标题钩子偏好）的可执行修改项。

### 第 5 步：交付闸门

发出复盘报告前逐项核验：

- [ ] 报告中每一个数字、百分比与条目数都与原始输入或脚本输出严格一致。
- [ ] 所有样本量 `< 3` 的分组均已显式标出「样本不足，仅供参考」，无把单条爆款夸大为规律。
- [ ] 归因只落到可验证变量，不凭空编造「算法限流」或未记录的读者心理。
- [ ] 报告遵循 `yanming-voice-zh` 原则，正文无中文感叹号、破折号与违禁 AI 腔；落盘后可用 `python3 ../yanming-voice-zh/scripts/style_guard.py <retro-report.md>` 自检。
