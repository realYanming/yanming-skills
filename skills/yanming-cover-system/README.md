# Yanming Cover System

面向 AI 工具、产品设计、Vibe Coding、教程与测评内容的 **精确 3:4 信息流高点击封面 Skill**。

它内置默认签名配色（酸性绿 `#B7FF00` + 干净白 + 深蓝黑），同时支持显式覆写为其他品牌主色；覆盖 5 种真人构图与 2 种无真人产品/证据变体，并附带支持 PNG / JPEG / WebP 的零依赖尺寸与动态安全区校验脚本。

![Yanming Cover System color palette](assets/palette.svg)

## 路由边界

- **使用本 Skill**：小红书、抖音主页、视频号主页等 3:4 信息流高点击封面。
- **使用 `yanming-editorial-visual-system`**：长文封面（5:2 / 2.35:1）、正文插图、流程图与 3:4 干货信息图/观点贴图卡片。

## 核心能力

- **精确 3:4 校验**：标准 1080 × 1440 px，零依赖脚本支持 PNG、JPEG、WebP（完整解析 `VP8 ` / `VP8L` / `VP8X`），并自动按图片宽高输出像素级 `safe_area_px` 与 `thumbnail_preview_px`。
- **默认签名色 + 可覆写**：默认酸性绿 `#B7FF00` 做视觉锤；其他品牌或栏目可显式指定主色覆写。
- **真人与无真人双轨**：有参考图时保持人物五官、发型和自然肤质一致；无人物参考图时自动使用「巨物产品/界面特写」或「前后对比证据」无真人变体，不强迫自拍。
- **务实中文出图策略**：≤ 8 字短标题允许新一代模型直出并逐字质检；多行复杂文案、特殊字形或出错时立刻切两阶段无字底图 + 可编辑文字层。

## 构图矩阵

| 类别 | 构图 | 适用场景 |
|---|---|---|
| 真人出镜 | `forced-perspective-hero` | 产品、工具、Skill、实操教程（默认） |
| 真人出镜 | `title-and-person-hammer` | 观点判断、方法论、职业经验 |
| 真人出镜 | `tool-orbit` | 工具合集、工作流栈、多平台对比 |
| 真人出镜 | `cinematic-scene` | 故事复盘、转变节点、强场景隐喻 |
| 真人出镜 | `proof-led-result` | 测评、前后对比、数据与案例结果 |
| 无真人变体 | `product-hero-no-person` | 巨物产品/界面特写 + 笔刷大字 |
| 无真人变体 | `proof-compare-no-person` | 前后对比证据图 + 笔刷大字 |

![Yanming Cover System safe-area guide](assets/safe-area.svg)

## 验证脚本

```bash
python3 scripts/validate_cover.py path/to/cover.webp
```

输出示例（1080 × 1440）：

```json
{
  "file": "path/to/cover.webp",
  "format": "webp",
  "width": 1080,
  "height": 1440,
  "ratio": 0.75,
  "exact_3_by_4": true,
  "minimum_size": true,
  "safe_area_px": {
    "left": 72,
    "right": 72,
    "top": 96,
    "bottom": 180,
    "inner_x": 72,
    "inner_y": 96,
    "inner_width": 936,
    "inner_height": 1164
  },
  "thumbnail_preview_px": {
    "width": 270,
    "height": 360
  },
  "pass": true
}
```

## 目录结构

```text
yanming-cover-system/
├── SKILL.md
├── README.md
├── agents/
│   └── openai.yaml
├── assets/
│   ├── palette.svg
│   └── safe-area.svg
├── references/
│   ├── visual-system.md
│   ├── layout-recipes.md
│   ├── prompt-recipes.md
│   └── qa-rubric.md
└── scripts/
    └── validate_cover.py
```
