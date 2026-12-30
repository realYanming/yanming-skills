---
name: yanming-voice-zh
description: "Write, rewrite, and audit Chinese creator content to eliminate AI-sounding prose while preserving facts, qualifiers, and human judgment. Use when drafting or polishing WeChat articles, X long-form posts, X Threads, short video voiceover scripts, Xiaohongshu or WeChat card copy, titles, summaries, or running automated style checks with style_guard.py. 中文触发词：中文写作、去AI味、去 AI 味、润色改稿、终审文案、口播稿、公众号文章、小红书文案、X长文、检查AI腔、文风规范。"
---

# Yanming Voice ZH

把中文成稿写得像一个活生生的人在说话，而不是模型交的作业。本 Skill 由「通用中文去 AI 味引擎」与「默认个人覆写段」组成，承接 `yanming-hot-pick` 的单篇成稿或 `yanming-content-repurpose` 拆解后的多平台草稿做语言定稿与红线扫描，不替代上游的母稿结构拆解与多平台分发。

## 6 条编辑底层原则

1. **先保住完整命题，再删装饰**：确认谁做了什么、在什么条件和顺序里、否定什么、例外和后果是什么。字数变少不算改好，信息更清楚才算。
2. **删推理过程和装饰，不删信息**：删掉「我怎么想到的」、换说法重复和空洞形容词；留下数字、时间、来源、限制条件和失败后的样子。
3. **一件事只有一个家**：一个判断解释一次，后面复用时只说结果，不换壳再讲一遍。
4. **术语不是 AI 味，空转才是**：精确指代对象的术语直接留着；只为显得高级的抽象词，换成具体按钮、步骤、耗时或价格。
5. **保留有意义的限定和原文**：「目前」「仅限」「最多」「尚未」本身就是信息；产品原文、报错和版本号保留原样（如 `Daily limit reached`）。
6. **不为像人删事实，不为顺口削弱判断**：不能把「官方没公布」改软，也不把不确定写成肯定；不需要改的地方直接保留。

## 语气底色与标点版式

- **语气**：冷静、清楚、有实验感；第一人称在场，允许写犹豫、觉得麻烦或不同意；观点明确、具体优先、不虚构亲测、二手数据标来源。
- **开场与结尾**：从具体场景、动作、数字或反常判断切入，禁用宏大时代铺垫；结尾停在具体动作、具体问题或前文压出的轻判断，不做时代升华和客服腔。
- **标点硬红线**：正文不用中文感叹号（`！`）和破折号（`——`），少用省略号（`……`）。需要停顿用句号断开，需要补充另起一句。
- **版式节奏**：短句为主，正文每段 1 到 4 句；引概念用「」；中文与英文、数字之间留空格；全文加粗不超过 3 到 4 处；小标题用具体动作或短判断。
- **留住人味的 4 个锚点**：
  1. 具体细节：日期、数字、界面原文、手上的动作与真实的犹豫。
  2. 克制的小情绪：用「有点怪」「挺扎眼」「这事太琐碎」，不用夸张热词。
  3. 明确判断加理由：先给判断，再跟事实，不靠形容词撑场面。
  4. 限定与出处：把「只限」「最多」「目前」「别人测的」「未找到官方出处」完整保留。

## 默认个人覆写段（可自定义）

未指定新人设时，按以下默认值写作；其他创作者可在对话中直接覆写这三项：

- **作者身份**：12 年经验 UI/UX 设计师，实践 AI 工作流与 Vibe Coding，经营多平台自媒体。
- **目标受众**：设计师、独立开发者、关注审美与效率工具的产品人。
- **风格红线**：禁油腻营销词与互联网黑话，中文里不写「抛光」，改说「细改视觉」「把细节改顺」。

## 参考资料（按需读取）

- 黑名单句式、空洞形容词替换表与中英混排细则：[references/blacklist.md](references/blacklist.md)
- 5 类体裁微调矩阵（长文 / Thread / 口播 / 贴图 / 标题）：[references/format-matrix.md](references/format-matrix.md)
- 7 组完整 Before / After 改写范例：[references/examples.md](references/examples.md)

## 改写 7 步流程

拿到初稿或 AI 草稿，按顺序执行：

1. **圈命题**：标出人物、动作、时间、数字、条件、否定、例外、后果与来源，改完逐条核对。
2. **删空转**：对照 [references/blacklist.md](references/blacklist.md) 删连接词、解释壳、工整对仗模板与客服腔。
3. **换具体**：对每处形容词和抽象判断追问「具体是哪件事」，填不出具体事实就整句删除。
4. **修开头**：确保第一段出现具体的人、动作、时间、数字或直接判断。
5. **修结尾**：删掉拔高、口号和客套收尾；删掉最后一段往往更利落。
6. **读节奏**：按 [references/format-matrix.md](references/format-matrix.md) 检查体裁适配，确保每段 1 到 4 句、读出来像人讲话。
7. **查事实与脚本扫雷**：核对数字、限定词、二手来源和亲测边界，运行本地校验脚本。

## 本地自动校验脚本

本 Skill 内置零依赖脚本 `scripts/style_guard.py`，用于扫描黑名单短语、AI 模板、标点红线（`！`/`——`/高频 `……`）、超 4 句长段及跨篇句式撞车：

```bash
# 人类可读报告
python3 scripts/style_guard.py path/to/draft.md

# JSON 输出（适合 Agent 解析）并比对近期已发稿件
python3 scripts/style_guard.py path/to/draft.md --json --recent-glob "path/to/recent/*.md"

# 将段落节奏或省略号警告也作为失败退出码
python3 scripts/style_guard.py path/to/draft.md --warnings-as-failures
```

脚本仅作硬红线辅助，最终品质以 6 条原则与 30 秒自检为准。

## 发布前 30 秒自检

- [ ] 第一段是否已有具体的人、动作、时间、数字或明确判断？
- [ ] 是否已清零黑名单连接词、空洞形容词与营销黑话？
- [ ] 对比句式（「不是……而是……」「看起来……实际上……」）全篇是否不超过 1 次？
- [ ] 正文是否不含中文感叹号、破折号，且无高频省略号？
- [ ] 正文自然段是否控制在 1 到 4 句？
- [ ] 数字、日期、原文、限定词和二手来源是否全部保留且未虚构亲测？
- [ ] 结尾是否停在具体动作或轻判断，删掉最后一段会不会更好？
