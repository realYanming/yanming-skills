---
name: yanming-cover-system
description: "Create high-impact exact 3:4 feed-first social cover images and production-ready prompts for AI tools, product design, Vibe Coding, tutorials, comparisons, and creator content. Supports real-person layouts and no-person product/proof variants, default acid-lime #B7FF00 signature styling (with explicit brand-color override), and PNG/JPEG/WebP validation. 中文触发词：3:4封面、小红书封面、抖音封面、视频号封面、高点击封面、酸性绿封面、真人封面、巨物封面、封面提示词、视觉锤封面。"
---

# Yanming Cover System

把选题、草稿、产品素材或实测结果转化为高点击 3:4 信息流封面。风格完全由显式视觉规则驱动，不引用或模仿任何第三方博主名称。

## 路由边界（先确认再动手）

- **归本 Skill**：小红书、抖音主页、视频号主页等信息流高点击 3:4 封面，追求 1 秒缩略图停留与强视觉锤。
- **反向路由到 `yanming-editorial-visual-system`**：长文封面（5:2 / 2.35:1 / 16:9）、文章正文插图、概念流程图，以及以文字/图表结构为主的 3:4 干货信息图与观点贴图卡片。

## 默认预设 / 可覆盖

未显式指定品牌视觉时，按以下默认值执行；用户可在提示中覆写主色或输出分辨率：

- **默认签名色**：酸性绿 `#B7FF00`（占比 12–18%）+ 干净白 `#F8FAF7` + 深蓝 `#071B35` / 墨黑 `#0B1014` 投影。
- **允许主色覆写**：显式指定其他品牌主色时，用指定色替换 `#B7FF00` 并保持同等对比度；仅在默认酸性绿模式下，偏黄/芥末/金色触发硬拦截。
- **默认画幅**：精确 `3:4`，默认 `1080 × 1440 px`，缩略图质检尺寸 `270 × 360 px`。

## 核心硬约束

- **精确 3:4**：标准输出 1080 × 1440 px 或更大的精确 3:4 倍数；拒收 2:3、4:5、9:16、补边或拉伸图。
- **1 秒缩略图可读**：缩至 270 × 360 px 时，第一眼必须能读清主标题核心词。
- **单一视觉主张**：一张封面只放 1 个视觉核心（1 位人物 + 1 个前景巨物或证据，或无真人变体中的 1 个核心产品/对比证据）+ 1 套标题层级。
- **中文标题零篡改**：已确认的标题必须逐字保留；有真人出镜时必须使用真实参考图，不编造默认人物长相。
- **安全区保护**：眼睛、嘴巴、手部、主标题与核心证据不得触碰左右 6.7%、顶部 6.7%、底部 12.5% 边距。

开始前读取 [references/visual-system.md](references/visual-system.md)；按所选构图读取 [references/layout-recipes.md](references/layout-recipes.md)；编写提示词时读取 [references/prompt-recipes.md](references/prompt-recipes.md)；交付前按 [references/qa-rubric.md](references/qa-rubric.md) 逐项质检。

## 输入收集

先从用户消息里自动提取已有信息，只对缺失项一次问一个问题：

1. **内容来源**：选题、草稿、脚本、产品介绍、截图或已定标题。
2. **是否真人出镜**：需要真人出镜时，请用户提供 1–3 张同一人物的清晰照片作为参考图 1（不重新编造五官特征）；用户未提供人像或明确做产品/对比封面时，直接切到「无真人出镜」构图变体，不强行索要自拍。
3. **辅助素材（可选）**：产品截图、界面、Logo、前后对比图或实物照，记为参考图 2、3 及后续编号。
4. **标题确认**：未确认标题时，先给 3 个编号候选（主钩子 4–12 个汉字，优先具体结果、反差或数字）。

颜色、字体、光影与元素站位由本系统自动路由，不逐项反问用户（除非用户主动指定品牌色覆写）。

## 构图自动路由

按内容类型从 [references/layout-recipes.md](references/layout-recipes.md) 自动选 1 种构图：

- **有真人出镜（5 种基础构图）**：
  - `forced-perspective-hero`（默认）：工具、Skill、新品发布与实操教程。
  - `title-and-person-hammer`：观点判断、方法论与职业经验。
  - `tool-orbit`：工具合集、工作流栈与多平台对比。
  - `cinematic-scene`：故事复盘、转变节点与强场景隐喻。
  - `proof-led-result`：测评、前后对比、数据与案例结果。
- **无真人出镜（2 种产品/证据变体）**：
  - `product-hero-no-person`：巨物产品/界面特写 + 笔刷大字。
  - `proof-compare-no-person`：前后对比证据图 + 笔刷大字。

## 中文标题出图策略

- **≤ 8 字短标题**：允许新一代高精度图像模型一步直出，成图后必须逐字核验字形、笔画与断行。
- **多行复杂文案、特殊字形或直出出错**：立刻切到两阶段流程，先生成预留暗底安静标题区的无字底图，再叠加可编辑文字层。

## 执行与校验

### 可直接调用生图工具时

1. 先检查全部参考图，再按 [references/prompt-recipes.md](references/prompt-recipes.md) 组装提示词直接生成。
2. 逐字核对渲染出的中文标题；字形异常立刻重试或转两阶段无字底图。
3. 本地有 PNG / JPEG / WebP 成图时，运行校验脚本检查精确 3:4、分辨率与动态像素安全区：

```bash
python3 scripts/validate_cover.py PATH_TO_IMAGE
```

4. 按 [references/qa-rubric.md](references/qa-rubric.md) 复核，存在硬性失败必须重做；通过后展示成图并写明精确像素尺寸。

### 仅需提示词或无生图工具时

固定返回 4 项：已确认标题、所选构图名与一句话理由、完整生成提示词、简洁排除项。

## 交付闸门

- `validate_cover.py` 通过：精确 3:4 且不小于 1080 × 1440 px（除非用户指定其他精确 3:4 尺寸）。
- 确认标题逐字准确，无缺字、重字或伪汉字。
- 默认酸性绿模式下主色保持清冷通透，无芥末黄、金黄或暖色偏色（显式覆写品牌色时按指定色校验）。
- 人物五官、手部与产品素材自然一致；缩至 270 × 360 px 一眼可读；关键元素全部落在安全区内。
