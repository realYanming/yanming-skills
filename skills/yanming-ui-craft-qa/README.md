# Yanming UI Craft QA

面向 Web 应用、浏览器插件、桌面端工具和交互 Demo 的设计师级界面走查 Skill。用「第一眼反廉价套壳闸门 + 6 维度 100 分制量表 + 精确到 px/色值/文案的 P0/P1/P2 修复清单」，把 AI 生成的粗糙初版界面稳步改到可公开发布的工艺水准。

## 核心能力

- **10 大 AI 模板病灶拦截**：第一时间抓出紫蓝霓虹、米白配浅红套壳、重阴影、卡片嵌套卡片、Emoji 充当图标、主次按钮打架和假数据堆砌等典型廉价感来源。
- **6 维度 100 分制量表**：从视觉层级（25）、排版间距（20）、色彩质感（20）、交互微状态（15）、边界承压（10）、首次体验与微文案（10）给出透明打分，执行「≥ 80 分且零 Hard Fail」放行线。
- **拒绝空洞点评**：强制每条整改项包含「具体位置 + 问题现象 + 为什么伤体验 + 精确改法（px / hex / 字重 / 文案 / 状态）」，改完可直接落代码。
- **兼容静态与运行态**：支持直接看运行截图、本地预览或前端组件源码；纯代码走查时显式标注需截屏复核项。

## 目录结构

```text
yanming-ui-craft-qa/
├── SKILL.md                           # 4 步走查流程与放行闸门
├── README.md                          # 说明文档
├── agents/
│   └── openai.yaml                    # 客户端元数据
├── references/
│   ├── anti-slop-patterns.md          # 10 大 AI 模板病灶与替代改法
│   ├── craft-rubric.md                # 6 维度 100 分制评分细则与 Hard Fail 红线
│   └── worked-example.md              # 轻量效率工具首屏完整走查样本
└── templates/
    └── qa-report-template.md          # 分级走查报告标准模板
```

## 快速用法

```text
$yanming-ui-craft-qa

这是我刚写好的浏览器插件 Popup 首屏截图（附 `Popup.tsx` 和 `styles.css`），目标视口 380×560。
请按 100 分制做一次完整 UI 走查，标出 P0/P1/P2 问题并给精确到 px 和色值的改法。
```

## 上下游协作

- 开工前产品范围与边界态定锚：`yanming-product-spec`
- 页面写完后的设计师级界面走查与细节修订：本 Skill（`yanming-ui-craft-qa`）
- 成品上线后的社媒封面与复盘配图：`yanming-cover-system` / `yanming-editorial-visual-system`
