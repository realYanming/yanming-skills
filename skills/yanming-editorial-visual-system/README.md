# Yanming Editorial Visual System

面向长文章阅读与知识沉淀场景的跨平台视觉 Skill。把已有文章、段落或观点转化为统一的文章头图、正文插图、对比/流程图和 3:4 干货贴图卡片，并让同一视觉概念在不同画幅下响应式重排。

## 核心能力

- **跨平台文章封面**：X Article（5:2）、公众号头图（2.35:1）、博客与 Newsletter 头图。
- **正文插图与信息图**：概念场景、产品界面示意、方案对比、3–5 步流程图、分类卡片与简洁数据图。
- **新增 3:4 干货贴图预设**：内置 `portrait_3_4`（1080×1440 px）及平台别名 `xhs_card`、`wechat_card`，专攻干货卡片与结构图。
- **3 套具象化 `style_lock` 预设**：提供 `magazine_editorial`、`engineering_blueprint`、`dark_instrument` 三套高审美预设，明确排除「米白 + 浅红廉价原型套壳感」和「紫蓝霓虹泛滥」。
- **比例与平台解耦 + 响应式重排**：支持 `panoramic`、`landscape`、`square`、`portrait` 四类布局族，改比例必重排，不靠裁切硬切。
- **零依赖校验脚本**：内置 `scripts/validate_visual.py`，纯 Python 3 标准库解析 PNG / JPEG / WebP，校验预设或自定义比例并输出像素级安全区。

## 常用预设速查

| 预设名 | 平台别名 | 比例 | 建议尺寸 | 布局族 |
|---|---|---:|---:|---|
| `article_hero` | `x_article` / `blog` / `newsletter` / `substack` | 5:2 | 1500×600 | `panoramic` |
| `wechat_cover` | `wechat_article` | 2.35:1 | 900×383 | `panoramic` |
| `editorial_landscape` | 正文插图默认 | 16:10 | 1600×1000 | `landscape` |
| `standard_wide` | 宽屏插图 | 16:9 | 1600×900 | `landscape` |
| `editorial_square` | 方形卡片 | 1:1 | 1080×1080 | `square` |
| `portrait_editorial` | 4:5 竖版卡片 | 4:5 | 1080×1350 | `portrait` |
| `portrait_3_4` | `xhs_card` / `wechat_card` | 3:4 | 1080×1440 | `portrait` |

## 与 `yanming-cover-system` 的分工

- **3:4 干货信息图 / 观点贴图卡片 / 正文竖版结构图** → 本 Skill（`yanming-editorial-visual-system`）。
- **3:4 信息流真人高点击流量封面（小红书/抖音/视频号视觉锤）** → `yanming-cover-system`。

## 运行校验脚本

```bash
# 使用预设或平台别名
python3 scripts/validate_visual.py hero.png --preset x_article
python3 scripts/validate_visual.py cover.webp --preset wechat_article
python3 scripts/validate_visual.py card.png --preset xhs_card

# 使用自定义比例与容差
python3 scripts/validate_visual.py diagram.png --ratio 16:10 --tolerance 0.015
```

## 目录结构

```text
yanming-editorial-visual-system/
├── SKILL.md
├── README.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── output-presets.yaml
│   ├── visual-language.md
│   ├── qa-checklist.md
│   └── worked-example.md
├── templates/
│   ├── cover-prompt.md
│   └── illustration-prompt.md
└── scripts/
    └── validate_visual.py
```
