# Yanming Content Retro

面向内容创作者的发布数据复盘与策略反哺 Skill。承接周期内真实发布记录（粘贴表格、Markdown 或 CSV 台账），按「选题来源 × 载体形态 × 封面构图 × 开头钩子」四维归因，搭配小样本防误判机制与内置分析脚本，把后台数据转成下周期可执行的加码、降频与上游调参动作。

## 核心能力

- **跨平台质量指标归一化**：不拿不同平台的绝对曝光量硬比，按 X、公众号、小红书、抖音/视频号各自的核心质量指标（互动率、收藏率、完播率、中位数浏览量）评估真实表现。
- **小样本防误判闸门**：内置 `MIN_SAMPLE = 3` 规则，凡单分组不足 3 条强制标为「样本不足，仅供参考」，防止把 1 条偶然爆款错当稳定规律。
- **四维交叉归因**：系统拆解 `source_type`、`carrier`、`cover_layout`、`hook_type` 对阅读与互动的真实贡献。
- **反哺上游 Skill**：复盘直接落到对 `yanming-hot-pick`、`yanming-content-repurpose`、`yanming-cover-system` 和 `yanming-editorial-visual-system` 的具体调参动作。
- **零依赖 CSV 分析脚本**：内置 `scripts/analyze_retro.py`（纯 Python 3 标准库），自动计算衍生比率、各维度均值与中位数、小样本标记与 `--json` 输出。

## 目录结构

```text
yanming-content-retro/
├── SKILL.md                           # 5 步复盘流程与交付闸门
├── README.md                          # 说明文档
├── agents/
│   └── openai.yaml                    # 客户端元数据
├── references/
│   ├── attribution-framework.md       # 跨平台指标口径、四维归因与小样本防误判规则
│   └── worked-example.md              # 10 条脱敏发布台账端到端复盘与调参范例
├── templates/
│   └── retro-report.md                # 周期复盘报告标准模板
└── scripts/
    └── analyze_retro.py               # 零依赖 Python 3 CSV 四维聚合分析脚本
```

## 运行分析脚本

```bash
# 输出人类可读 Markdown 聚合报告
python3 scripts/analyze_retro.py path/to/publish-log.csv

# 输出结构化 JSON（默认 --min-sample 3）
python3 scripts/analyze_retro.py path/to/publish-log.csv --json
```

## 上下游协作

- 反哺上游选题权重与阈值：`yanming-hot-pick`
- 反哺上游载体重心与包装角度：`yanming-content-repurpose`
- 反哺视觉构图与封面策略：`yanming-cover-system` / `yanming-editorial-visual-system`
- 复盘报告文风自检：`yanming-voice-zh`（`scripts/style_guard.py`）
