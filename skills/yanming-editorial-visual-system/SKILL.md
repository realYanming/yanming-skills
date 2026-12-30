---
name: yanming-editorial-visual-system
description: "Create cross-platform editorial visuals for long-form content, including article covers, hero images, inline illustrations, concept diagrams, comparison cards, workflow visuals, and 3:4 knowledge/editorial cards. Supports responsive recomposition across panoramic, landscape, square, and portrait ratios, three concrete style_lock presets, and PNG/JPEG/WebP validation via validate_visual.py. 中文触发词：文章封面、公众号封面、X文章头图、正文插图、概念图、对比图、流程图、编辑型信息图、干货贴图、3:4贴图卡片、响应式配图。"
---

# Yanming Editorial Visual System

把已有文章、段落或观点转化为跨平台文章封面、正文插图和编辑型信息图。核心原则是先确定用途与输出规格，再按目标比例响应式重排，绝不用简单裁切代替构图。

## 路由边界（目的优先于比例）

1. 用户明确指定 Skill 时，遵循用户选择。
2. 视觉服务于长文阅读、结构解释或干货卡片沉淀时，使用本 Skill。
3. **关于 `3:4` 的明确分工**：
   - `3:4` 干货信息图、观点贴图卡片、正文竖版结构图 → **归本 Skill**（使用 `portrait_3_4` / `xhs_card` / `wechat_card` 预设）。
   - `3:4` 信息流真人高点击流量封面（小红书/抖音/视频号视觉锤封面）→ **反向路由到 `yanming-cover-system`**。
4. 本 Skill 不负责撰写或改写全文、事实研究、完整 PPT、超长瀑布流信息图或电商详情页；可提炼来源信息，但不得编造任何事实、UI 或数字。

## 按需读取参考资源

- 比例、尺寸、布局族与安全区：[references/output-presets.yaml](references/output-presets.yaml)
- 编辑视觉语言与 3 套可选 `style_lock` 预设：[references/visual-language.md](references/visual-language.md)
- 完整端到端范例（文章段落 → 提示词）：[references/worked-example.md](references/worked-example.md)
- 文章封面提示词模板：[templates/cover-prompt.md](templates/cover-prompt.md)
- 正文插图与信息图模板：[templates/illustration-prompt.md](templates/illustration-prompt.md)
- 交付前质检清单：[references/qa-checklist.md](references/qa-checklist.md)

## 执行工作流

### 1. 提炼视觉 Brief

从文章、段落、标题、截图或产品资料中提取：核心观点（1 句话）、资产类型（`article_cover` / `inline_illustration` / `editorial_infographic`）、精确主标题（已有标题逐字保留）、主视觉对象、结构关系（对比/流程/分类/层级/因果/单概念）与事实边界。

一张封面只表达 1 个主张；一张插图或卡片只解释 1 个概念或 1 组紧密关系。

### 2. 确定 Output Spec（比例与平台解耦）

优先级：`明确像素尺寸` → `明确宽高比` → `平台默认预设` → `资产类型默认预设`。平台预设永远不得覆盖用户明确指定的尺寸或比例；若尺寸与比例冲突，以明确像素尺寸为准并在 Output Spec 中提示。

常用默认预设（完整列表见 `references/output-presets.yaml`）：

- 通用文章封面 / X Article：`article_hero`（`5:2`，`1500x600`，`panoramic`）
- 公众号文章封面：`wechat_cover`（`2.35:1`，`900x383`，`panoramic`）
- 正文插图与横向信息图：`editorial_landscape`（`16:10`，`1600x1000`，`landscape`）
- 小红书 / 公众号竖版干货贴图：`portrait_3_4`（`3:4`，`1080x1440`，`portrait`）

### 3. 响应式布局族与视觉预设

按 `width / height` 自动归类布局族，跨比例输出时必须重新组织空间关系，严禁裁切套用：

- `ratio >= 2.3` → `panoramic`（标题区与主视觉左右分工，1 个主视觉 + 1 句辅助信息）
- `1.45 <= ratio < 2.3` → `landscape`（左右或上下混合，可容纳 3–5 个并列场景/步骤）
- `0.9 <= ratio < 1.45` → `square`（标题在上、视觉在中、结论在下）
- `ratio < 0.9` → `portrait`（标题置顶、纵向堆叠，卡片保持 3–4 张以内）

**默认视觉预设（可覆盖）**：未指定品牌视觉时，从 [references/visual-language.md](references/visual-language.md) 的 3 套 `style_lock` 预设中选 1 套锁定全系列：

- `magazine_editorial`（高对比现代杂志编辑风）
- `engineering_blueprint`（冷静工程蓝图风）
- `dark_instrument`（暗底精密仪器风）

明确排除千篇一律的「米白 + 浅红廉价原型套壳感」和「紫蓝霓虹泛滥」。

### 4. 生成图片或完整提示词

- 有生图工具时：先检查全部参考图，保持人物、Logo 与真实 UI 忠实不编造；多行复杂中文优先采用「先出留白底图 + 后叠可编辑文字」两阶段策略；多比例变体分别独立构图。
- 仅需提示词时：固定输出 `output_spec`、`style_lock`、视觉概念与布局说明、完整生成提示词和简洁排除项。

### 5. 交付前脚本校验与质检

本地有 PNG / JPEG / WebP 成图时，先运行零依赖校验脚本核对尺寸、目标比例、布局族与像素安全区：

```bash
# 按预设或平台别名校验
python3 scripts/validate_visual.py PATH_TO_IMAGE --preset x_article
python3 scripts/validate_visual.py PATH_TO_IMAGE --preset xhs_card

# 或按自定义比例校验
python3 scripts/validate_visual.py PATH_TO_IMAGE --ratio 16:10
```

脚本通过后，逐项完成 [references/qa-checklist.md](references/qa-checklist.md)，汇报最终像素尺寸、实测比例与布局族。
