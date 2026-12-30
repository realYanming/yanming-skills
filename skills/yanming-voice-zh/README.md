# Yanming Voice ZH

中文去 AI 味写作规范与自动检查套件。核心引擎面向所有中文创作者，个人定位与口癖规则收在默认覆写段里，方便直接套用或替换成自己的声音。

## 核心能力

- **6 条底层编辑原则**：先保住完整命题和限定条件，再删装饰和空转，不为了「像人」删掉事实。
- **标点与节奏硬规范**：短句为主、每段 1 到 4 句、正文禁用中文感叹号与破折号、少用省略号。
- **5 类体裁微调矩阵**：覆盖公众号/X 长文、X Thread、视频口播稿、小红书/公众号贴图卡片、标题与摘要。
- **7 组 Before / After 范例**：包含开头、抽象判断、空洞形容词、结尾、互动引导、视频口播稿与贴图短文案。
- **零依赖校验脚本**：内置 `scripts/style_guard.py`，支持黑名单句式、AI 正则模板、标点红线（自动跳过代码块/行内代码/URL）、超 4 句长段检测、跨篇撞车检测和 `--json` 输出。

## 目录结构

```text
yanming-voice-zh/
├── SKILL.md                     # 核心原则、语气版式、7 步流程与 30 秒自检
├── README.md                    # 说明文档
├── agents/
│   └── openai.yaml              # 客户端元数据
├── references/
│   ├── blacklist.md             # 完整 AI 味黑名单与形容词替换表
│   ├── format-matrix.md         # 5 类体裁微调对照表
│   └── examples.md              # 7 组高质量 Before / After 改写对照
└── scripts/
    └── style_guard.py           # 零依赖 Python 3 自动校验脚本
```

## 运行校验脚本

```bash
# 基础检查
python3 scripts/style_guard.py draft.md

# JSON 输出，供 Agent 自动化改写闭环解析
python3 scripts/style_guard.py draft.md --json

# 叠加近期稿件，检查句式骨架是否撞车
python3 scripts/style_guard.py draft.md --recent-glob "posts/2026-*.md" --recent-count 7

# 将 warn 也视为失败返回非零退出码
python3 scripts/style_guard.py draft.md --warnings-as-failures
```

## 上下游协作

- 上游选题与标题方向：`yanming-hot-pick`
- 下游 3:4 信息流封面：`yanming-cover-system`
- 下游长文封面、正文插图与 3:4 干货贴图：`yanming-editorial-visual-system`
