# Yanming Launch Kit

面向独立开发者、设计师与产品人的产品发布物料与商店包装 Skill。承接开工前定锚（`yanming-product-spec`）与交付前界面走查（`yanming-ui-craft-qa`），基于仓库真实代码与配置事实，一次备齐上线所需的全部对外展示材料。

## 核心能力

- **真实事实账本先行**：从 `README.md`、`package.json`、`manifest.json`、`CHANGELOG.md` 提取真实能力、版本号、限制与权限，拒绝虚构功能与假数据。
- **一句话高转化定位**：用「对象 + 场景 + 1 步解决麻烦 + 差异化」公式统一全部渠道口径。
- **商店与仓库双套展示物料**：覆盖 GitHub README 首屏价值块、Chrome Web Store 与 Product Hunt 描述，并内置浏览器插件权限与隐私合规自检表。
- **5 张卖点截图 + 20–30 秒 Demo 录屏分镜**：按「痛点反差 → 核心动作 → 关键亮点 → 边界与隐私 → 行动召唤」排布视觉证明，告别千篇一律的静态菜单截图。
- **零打扰轻转化核对 + 多平台首发帖**：检查分享、导流、赞助或合规推荐位是否克制，并同步交付 X、小红书、公众号三平台首发帖（接入 `yanming-voice-zh` 去 AI 味校验）。

## 目录结构

```text
yanming-launch-kit/
├── SKILL.md                               # 5 步发布准备流程与交付闸门
├── README.md                              # 说明文档
├── agents/
│   └── openai.yaml                        # 客户端元数据
├── references/
│   ├── store-and-readme-playbook.md       # README 首屏、商店文案与权限隐私合规检查
│   ├── screenshot-and-demo-shots.md       # 5 张核心卖点截图与 20–30s Demo 录屏分镜规范
│   └── worked-example.md                  # 独立浏览器效率插件完整发布物料范例
└── templates/
    └── launch-pack.md                     # 可复制落盘的发布物料总包模板
```

## 快速用法

```text
$yanming-launch-kit

请读取当前目录的 README.md、manifest.json 和 package.json，为这个浏览器插件整理一份完整发布物料包：
1. 一句话中英文定位
2. GitHub README 首屏块与 Chrome Web Store 商店页文案（含权限合规说明）
3. 5 张商店截图分镜与 25 秒 Demo 录屏提纲
4. X 与小红书首发帖初稿
```

## 上下游协作

- 上游产品定锚：`yanming-product-spec`
- 上游交付前界面走查：`yanming-ui-craft-qa`
- 首发帖终稿去 AI 味：`yanming-voice-zh`（`scripts/style_guard.py`）
- 配套视觉生产：`yanming-cover-system` / `yanming-editorial-visual-system`
- 上线后数据复盘：`yanming-content-retro`
