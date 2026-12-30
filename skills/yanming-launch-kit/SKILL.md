---
name: yanming-launch-kit
description: "Prepare real-world launch materials and store packaging for indie web apps, browser extensions, desktop utilities, and interactive demos. Extracts verified product facts, crafts one-line positioning, builds GitHub README hero blocks, Chrome Web Store / Product Hunt copy with permission compliance checks, 5-shot screenshot & 20-30s demo outlines, subtle conversion hooks, and multi-platform launch posts. 中文触发词：产品发布、上线物料、商店包装、Chrome商店、Product Hunt、GitHub README、发布帖、首发文案、截图分镜、Demo录屏、独立产品上线。"
---

# Yanming Launch Kit

打通独立产品从「界面走查通过」到「体面上线发布」的最后一公里，基于真实代码和文档事实，一次性产出仓库首屏、应用商店页、截图分镜、录屏提纲与首发帖。

## 职责边界

- **只做**：真实产品事实提取、一句话高转化定位、GitHub README 首屏价值块、Chrome Web Store / Product Hunt 商店文案与权限隐私合规自检、5 张卖点截图分镜与 20–30 秒 Demo 录屏提纲、零打扰轻转化入口核对、多平台首发帖初稿。
- **不做**：开工前产品边界与状态机定锚（上游交 `yanming-product-spec`）、页面像素与交互走查（上游交 `yanming-ui-craft-qa`）、中文终稿深度去 AI 味（审校交 `yanming-voice-zh`）、生成 3:4 流量封面或长文配图（交 `yanming-cover-system` / `yanming-editorial-visual-system`）。

## 输入约定（解耦优先）

1. 优先读取当前项目仓库里的真实文件（如 `README.md`、`package.json`、`manifest.json`、`CHANGELOG.md`）或用户直接粘贴的产品资料与运行截图。
2. 找不到仓库文件时不报错，只向用户追问缺失的 2 到 3 项核心事实（产品解决什么问题、目标用户是谁、有哪些真实限制或权限）。
3. 严禁编造未实现的功能、虚构用户数、捏造基准测试成绩或夸大兼容范围。

## 默认预设 / 可覆盖

- **适用形态**：轻量 Web 应用、浏览器插件、桌面端效率工具、开源仓库或交互 Demo（团队商业软件可覆盖扩展）。
- **首发渠道默认**：GitHub + Chrome Web Store / Product Hunt + X / 小红书 / 公众号。
- **语言红线**：遵循 `yanming-voice-zh` 规范，正文短句为主，每段 1 到 4 句，零中文感叹号、零破折号、零油腻营销词。

## 按需读取参考资料

- GitHub README 首屏、应用商店文案与权限隐私自检：[references/store-and-readme-playbook.md](references/store-and-readme-playbook.md)
- 5 张核心卖点截图分镜与 20–30 秒 Demo 录屏提纲：[references/screenshot-and-demo-shots.md](references/screenshot-and-demo-shots.md)
- 可复制落盘的发布物料总包模板：[templates/launch-pack.md](templates/launch-pack.md)
- 端到端脱敏范例（独立浏览器效率插件发布总包）：[references/worked-example.md](references/worked-example.md)

## 核心 5 步工作流

### 第 1 步：提取真实产品事实清单

动手写任何宣传文案前，先从仓库配置、代码或用户说明中整理硬事实账本：

- **基础事实**：产品名、当前版本号、支持平台/浏览器版本、开源协议或定价方式。
- **核心能力**：已真实跑通的 3 到 5 个核心动作（写出输入、动作与可见结果）。
- **边界与限制**：文件大小上限、离线/本地处理边界、暂不支持的场景。
- **权限与隐私**：申请的每一项系统或浏览器权限及对应最小用途，数据是否离开本地设备。

### 第 2 步：定锚一句话高转化定位

按固定公式写死 1 句人话定位，作为全部渠道物料的唯一主轴：

> **谁** + **在什么高频场景** + **1 步解决什么具体麻烦** + **和默认方案的真实差别**

检验标准：去掉所有形容词后，这句话依然说得清对象、场景与结果；字数控制在 28 到 48 个汉字（英文 12 到 20 词）。

### 第 3 步：产出商店与仓库展示物料

按 [references/store-and-readme-playbook.md](references/store-and-readme-playbook.md) 输出两套即用文本：

1. **GitHub README 首屏价值块**：一句话定位、1 张主演示图/GIF 占位、30 秒安装/体验步骤、3 到 5 条真实能力与边界声明。
2. **Chrome Web Store / Product Hunt 展示包**：一句话标语（Tagline）、首屏短描述、结构化特性段、首发 Maker 评论骨架，以及 **权限与隐私合规自检清单**（防止插件商店因权限说明不清被拒审）。

### 第 4 步：规划 5 张卖点截图分镜与 20–30 秒 Demo 录屏

按 [references/screenshot-and-demo-shots.md](references/screenshot-and-demo-shots.md) 设计视觉证明序列，严禁只放 5 张长得差不多的静态设置页：

1. **图 1（痛点反差 / 主界面结果）**：一眼看清能出什么结果。
2. **图 2（核心 1 步动作）**：展示最关键的输入与操作触发。
3. **图 3（关键差异化亮点）**：对比默认笨办法省掉的步骤或细节。
4. **图 4（边界承压 / 隐私信任）**：展示本地处理、安全区或真实复杂数据表现。
5. **图 5（轻行动召唤 / 安装入口）**：收在清晰的使用场景或安装方式。

同步产出 20–30 秒静音可读的 Demo 录屏分镜表（精确到秒段、鼠标动作、屏幕聚焦与字幕条）。

### 第 5 步：轻转化入口检查与多平台首发帖

按 [templates/launch-pack.md](templates/launch-pack.md) 完成收尾交付：

1. **零打扰轻转化核对**：检查导出/分享水波、文档与主页导流、赞助或合规推荐位是否完全不打断核心主路径。
2. **多平台首发帖**：分别输出适配 X（短而直接、附演示图槽）、小红书（场景切入 + 实测对比 + 收藏导向）、公众号（背景复盘 + 解决路径 + 获取方式）的首发文案。

## 交付闸门与下游交接

输出前逐项确认，不通过则立刻修正：

- [ ] 版本号、已实现功能、支持平台与权限说明全部来自真实文件，零虚构功能与假数据。
- [ ] 5 张截图分镜各担 1 个不同证明任务，20–30 秒 Demo 录屏静音可读。
- [ ] 浏览器插件类已核对权限最小化与隐私政策一致性，轻转化入口不拦路。
- [ ] 中文首发帖已按 `yanming-voice-zh` 原则自查，落盘后运行 `python3 ../yanming-voice-zh/scripts/style_guard.py <launch-pack.md>` 扫雷。

下游衔接：3:4 高点击封面交 `yanming-cover-system`，长文配图与商店说明图交 `yanming-editorial-visual-system`，上线后数据复盘交 `yanming-content-retro`。
