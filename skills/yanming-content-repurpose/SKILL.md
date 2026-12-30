---
name: yanming-content-repurpose
description: "Turn an approved topic, notes, or rough draft into one structured master draft and repurpose it cleanly across WeChat/X long-form articles, X Threads, 3:4 Xiaohongshu/WeChat knowledge card outlines, and 45-60s short video scripts with shotlists, plus non-repetitive cover/title/hook packaging. 中文触发词：母稿、一鱼多吃、多平台拆解、内容复用、内容分发、长文转口播、长文转小红书、小红书贴图大纲、X Thread、短视频分镜、标题封面开头防重复。"
---

# Yanming Content Repurpose

把一条已定选题、零散笔记或旧草稿，先压成 1 份结构化母稿，再按目标平台拆成多载体成品，并做「封面 / 标题 / 开头」防重复包装。

## 职责边界

- **只做**：事实清单与单一判断锁定、母稿骨架与正文起草、多平台载体拆解（长文 / X Thread / 3:4 贴图页纲 / 45–60 秒口播与分镜表）、视觉插槽标注、封面/标题/开头防重复包装。
- **不做**：候选池打分与筛选（上游交 `yanming-hot-pick`）、终稿深度去 AI 味改写（正文审校交 `yanming-voice-zh`）、生成 3:4 流量封面图（交 `yanming-cover-system`）、生成长文头图/插图或 3:4 干货卡片图（交 `yanming-editorial-visual-system`）。

## 输入约定（解耦优先）

1. 优先读取用户在对话中直接粘贴的选题决策卡、素材笔记、链接摘要、旧草稿，或用户明确指定的本地文件。
2. 若用户未提供路径，可按需检查当前工作区是否存在 `media-studio/02-母稿与脚本/` 并参考已有命名或草稿；找不到时不报错，直接基于当前对话输入开工。
3. 未明确目标平台时，先根据素材密度建议 1 个主载体加 1 到 2 个衍生载体，由用户确认或直接按最稳妥组合输出。

## 默认预设 / 可覆盖

未显式指定新定位时，沿用以下默认值；其他创作者可在对话中直接覆写：

- **创作者视角**：12 年经验 UI/UX 设计师，聚焦 AI 工作流、产品判断与 Vibe Coding。
- **目标受众**：设计师、独立开发者、看重审美与效率工具的产品人。
- **内容矩阵**：长文（公众号 / X）、X Thread、3:4 干货贴图（小红书 / 公众号）、45–60 秒短视频口播。
- **语言红线**：遵循 `yanming-voice-zh` 底层原则，正文短句为主，每段 1 到 4 句，不用中文感叹号与破折号。

## 按需读取参考资料

- 母稿 4 段结构与事实分级规范：[references/master-draft-structure.md](references/master-draft-structure.md)
- 4 类平台拆解打法与视觉插槽规范：[references/platform-playbooks.md](references/platform-playbooks.md)
- 封面 / 标题 / 开头防重复包装与 3 角度组合规则：[references/packaging-and-anti-dup.md](references/packaging-and-anti-dup.md)
- 端到端完整范例（1 份母稿拆成 4 种载体）：[references/worked-example.md](references/worked-example.md)

## 核心 5 步工作流

### 第 1 步：锁定事实清单与单一核心判断

开工前先建两栏账本，再落笔：

1. **事实清单（三类标清来源）**：
   - `官方事实`：文档原文、版本号、定价、限制条款或发布会记录。
   - `二手数据`：第三方实测、公开案例或媒体报道，必须保留出处与限定条件。
   - `个人观察 / 推断`：本人真实操作结果或经验判断，严禁把二手内容写成「亲测」。
2. **单一核心判断**：用 1 句话写清本篇要站住的观点，整份母稿与全部衍生版本只服务这 1 个判断。

### 第 2 步：产出 1 份精炼母稿

按 [references/master-draft-structure.md](references/master-draft-structure.md) 组织 4 段骨架：

1. **具体场景或反常判断切入**：用真实操作动作、报错原文、数字或反差现象起手，不做宏大背景铺垫。
2. **核心判断与理由**：直接亮明观点，只讲支撑这个判断的硬理由，不堆叠泛泛罗列。
3. **证据链与边界条件**：列出可核对的数字、截图位或对比案例，同时写清适用范围与失效边界。
4. **具体动作收尾**：停在读者立刻能查、能试或能改的 1 个动作，不做时代升华。

### 第 3 步：按载体拆解多平台成品

按 [references/platform-playbooks.md](references/platform-playbooks.md) 拆解用户需要的载体（单薄素材只出主载体，不硬拆）：

- **公众号 / X 长文**：保留完整推理节奏，用动作型或短判断小标题切段，并在关键段落显式标注 `[视觉插槽: preset / 概念关系]`，直接交给 `yanming-editorial-visual-system`。
- **X Thread**：首帖高信息密度钩子；单条控制在 140 到 220 字左右且独立成立；去掉过渡废话；尾帖留 1 个具体讨论问题。
- **小红书 / 公众号 3:4 贴图大纲**：给出封面大字加 4 到 6 页单页核心句、视觉结构提示与留白建议，直接喂给 `yanming-editorial-visual-system`（`xhs_card` / `wechat_card`）。
- **45–60 秒短视频口播与分镜表**：按「0–3 秒钩子 / 推进 / 反转或证据 / 结尾动作」输出表格，逐行写清时长、口播词、对应画面或录屏动作、屏幕字卡提示。

### 第 4 步：收尾包装与防重复检查

按 [references/packaging-and-anti-dup.md](references/packaging-and-anti-dup.md) 执行三层分工：

- **封面管停留**：极短视觉钩子（4 到 12 字），给反差、数字或结果，交 `yanming-cover-system`。
- **标题管点击**：承接封面给出明确对象与收益，不逐字照抄封面大字。
- **开头管留下**：前 2 句直接进入场景或证据，不复述标题，不喊口号。

固定交付 **3 组不同切入角**（例如：痛点纠偏角、实测数字角、工作流对比角）的「封面大字 + 标题 + 首句」组合供选用。

### 第 5 步：交付闸门与下游交接

输出前逐项核对，不通过则立刻修稿：

- [ ] 所有数字、日期、版本号、限定词与二手出处可回溯，零虚构亲测。
- [ ] 各平台版本围绕同一个核心判断展开，未把长文机械截断当短内容。
- [ ] 封面、标题、开头三者信息递进，无逐字重复或同义空转。
- [ ] 已对照 `yanming-voice-zh` 原则做初审，正文无中文感叹号、破折号与违禁 AI 腔。

若已落盘 Markdown 文件，提示用户运行去 AI 味脚本扫雷：

```bash
python3 ../yanming-voice-zh/scripts/style_guard.py path/to/draft.md
```

同时标明下一步衔接：终稿润色交 `yanming-voice-zh`，3:4 流量封面交 `yanming-cover-system`，长文头图/插图与 3:4 干货贴图交 `yanming-editorial-visual-system`。
