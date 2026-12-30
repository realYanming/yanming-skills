---
name: yanming-ui-craft-qa
description: "Run a 12-year UI/UX designer-grade craft audit and rework pass on Web apps, browser extensions, desktop tools, and interactive Demos. Intercepts 10 AI template anti-slop defects first, scores across a 6-dimension 100-point rubric (pass >= 80 with zero Hard Fails), and outputs P0/P1/P2 fixes with exact px, color hex, copy, and state specs. 中文触发词：UI走查、设计走查、界面评审、UI优化、细改视觉、视觉打磨、前端审美、去AI模板感、界面质检、UX走查、把细节改顺。"
---

# Yanming UI Craft QA

用 12 年 UI/UX 设计师的眼睛，给 Web 应用、浏览器插件、桌面端工具和交互 Demo 做交付前走查与返工定级，把「能跑但一眼像 AI 套壳」的界面改到克制、清晰、耐看。

## 职责边界

- **只做**：运行态截图、预览页或前端代码的界面走查、反廉价套壳拦截、6 维度 100 分制打分、P0/P1/P2 精确改法清单与按需前端细节修订。
- **不做**：开工前的产品边界与功能裁剪（上游交 `yanming-product-spec`）、上线前的商店包装与首发物料（下游交 `yanming-launch-kit`）、社媒 3:4 流量封面图（交 `yanming-cover-system`）、长文头图或编辑信息图（交 `yanming-editorial-visual-system`）。

## 输入约定（解耦优先）

1. 优先审查用户提供的运行截图、本地预览 URL、组件/样式代码，或由当前工作区打开的真实渲染页面。
2. 开审前必须确认 3 项上下文：目标产品形态（Web / 插件 / 桌面工具 / Demo）、核心目标设备视口（如 `1440×900` 与 `390×844`）、本次走查范围（首屏 / 关键表单 / 全流程）。
3. 仅拿到代码而无运行截图时，明确标注「基于静态代码推断，像素对齐与渲染对比度需结合真实截屏复核」，不把猜测写成实测。

## 默认审美立场 / 可覆盖

- **核心原则**：拒绝廉价 AI 默认模板感，包括紫蓝霓虹泛滥、米白配浅红原型套壳、无节制大投影和廉价 Emoji 充当 UI 图标。
- **克制不等于枯燥**：鼓励高对比排版、明确视觉重心、干净的 1px 结构线、精准色彩克制（必要时允许大胆高饱和强调色）与贴近物理直觉的微交互反馈。
- **允许品牌覆写**：若项目已有成熟 Design Token 或品牌规范，优先以项目既有规范为基准，再套用本走查闸门检查一致性。

## 按需读取参考资料

- 10 大 AI 模板病灶与第一眼拦截标准：[references/anti-slop-patterns.md](references/anti-slop-patterns.md)
- 6 维度 100 分制走查量表与 Hard Fail 红线：[references/craft-rubric.md](references/craft-rubric.md)
- 分级走查报告输出模板：[templates/qa-report-template.md](templates/qa-report-template.md)
- 完整端到端走查样本（轻量效率工具首屏）：[references/worked-example.md](references/worked-example.md)

## 核心 4 步走查流程

### 第 1 步：收集评审上下文与界定范围

先确认页面所处阶段与视口，记录本次走查的输入形态（真实运行截屏 / 本地可交互页面 / 前端源码），并明确「页面当前要让用户做的唯一主动作是什么」。连主动作都说不清的页面，先回退到 `yanming-product-spec` 收口再做视觉细改。

### 第 2 步：过「第一眼反廉价套壳闸门」

按 [references/anti-slop-patterns.md](references/anti-slop-patterns.md) 在 10 秒内先扫 10 大 AI 模板病灶，重点拦截：

1. 紫蓝霓虹渐变与发光卡片泛滥
2. 米白底加浅红/粉橘圆角胶囊的廉价原型套壳感
3. 无节制大面积高斯投影（高 blur、高不透明度黑影）
4. 卡片套卡片再套卡片的无效嵌套盒子
5. 用系统彩色 Emoji 充当正式功能图标
6. 页面内多个按钮全是实心高饱和主色，主次打架
7. 标题、副标题、正文与辅助信息缺乏清晰字号与字重梯度
8. 硬塞毫无意义的假数据看板、假增长曲线或装饰性徽章

只要命中 Hard Fail 级病灶，即使页面功能正常，也不得判定放行。

### 第 3 步：跑 6 维度 100 分制量化走查

按 [references/craft-rubric.md](references/craft-rubric.md) 逐项打分并给出扣分依据：

| 维度 | 满分 | 重点检查项 |
|---|---:|---|
| 1. 视觉层级与视线动线 | 25 | 3 秒能否找到唯一主动作、主次按钮权重、信息分组清晰度 |
| 2. 排版对齐与间距节奏 | 20 | 4/8px 栅格、字号字重梯度、行高与留白呼吸感、基线对齐 |
| 3. 色彩对比度与质感 | 20 | 文本 WCAG 对比度、主强调色占比控制、边框/底色层次 |
| 4. 交互微状态与动效反馈 | 15 | Hover / Focus / Active / Disabled / Loading 齐备、动效克制 |
| 5. 边界态与真实数据承压 | 10 | 空态、超长文案截断、报错条、390px 窄屏不溢出 |
| 6. 首次体验与微文案 | 10 | 按钮动词明确、空态引导清晰、无机器翻译腔与占位废话 |

**放行闸门**：总分 **≥ 80 分** 且 **零 Hard Fail** 方可放行；60–79 分需完成全部 P0/P1 修订后复检；低于 60 分建议重构首屏结构后再细改。

### 第 4 步：输出精确可执行修复清单

严格按 [templates/qa-report-template.md](templates/qa-report-template.md) 分级输出修复项：

- **P0（阻断体验）**：主路径不可见、文字对比度不足、溢出遮挡、交互无反馈、命中 Hard Fail。
- **P1（明显显粗糙）**：间距错位、层级打架、缺微状态、套壳模板味重、微文案含糊。
- **P2（质感加分）**：字体渲染微调、弹簧微动效、键盘快捷键提示、细节边框质感。

**反空话铁律**：每一条问题必须写全 4 项：**具体位置 + 问题现象 + 为什么伤体验 + 精确可执行改法**（必须落到具体 `px`、色值、字号/字重、文案改写或状态定义），严禁只写「建议优化排版」「提升视觉层次」类空话。

若用户要求直接改代码，按 P0 → P1 → P2 顺序修改，并在改完后对照原清单逐条复测截图。走查放行后，可移交 `yanming-launch-kit` 整理 README、商店页、卖点截图与首发帖。
