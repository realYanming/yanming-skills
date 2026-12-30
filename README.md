# yanming-skills

面向「产品设计 × AI 工作流 × Vibe Coding」创作者的 4 环自媒体与视觉 Skill 套件。

这套仓库按「通用引擎 + 默认个人预设」组织。你可以直接按默认配置跑通全流程，也可以只替换定位、语气覆写或品牌主色，把它套到自己的账号体系里。所有 Skill 均遵循标准 Agent Skills 目录格式，兼容 Orca、Antigravity、Claude Code、Codex、WorkBuddy 与 `npx skills`。

## 包含的 4 个 Skill

| 环节 | Skill | 职责 | 内置脚本 |
|---|---|---|---|
| 1. 选题与分流 | [yanming-hot-pick](skills/yanming-hot-pick/SKILL.md) | 候选池五维打分、常青权重豁免、来源三分型、一鱼多吃载体路由与 3 条硬拦截 | 无 |
| 2. 写作与去 AI 味 | [yanming-voice-zh](skills/yanming-voice-zh/SKILL.md) | 中文去 AI 味规范、5 类体裁微调矩阵、7 步改写流程与发布前 30 秒自检 | `scripts/style_guard.py` |
| 3. 信息流高点击封面 | [yanming-cover-system](skills/yanming-cover-system/SKILL.md) | 精确 3:4 社交封面系统、5 种真人/无真人构图、默认酸性绿预设与安全区校验 | `scripts/validate_cover.py` |
| 4. 长文与编辑视觉 | [yanming-editorial-visual-system](skills/yanming-editorial-visual-system/SKILL.md) | 跨平台文章头图、正文插图、干货信息图与 3:4 贴图卡片、响应式构图重排 | `scripts/validate_visual.py` |

## 4 环工作流

```text
候选素材 / 闪念 / 实战复盘
        │
        ▼
[1] yanming-hot-pick
    五维打分（含常青权重豁免）+ 来源三分型 + 一鱼多吃载体路由 + 3 条硬拦截
        │
        ▼
[2] yanming-voice-zh
    按目标体裁撰写与去 AI 味改写 → style_guard.py 自动扫描红线
        │
        ├───────────────────────────────────────┐
        ▼                                       ▼
[3] yanming-cover-system                [4] yanming-editorial-visual-system
    3:4 信息流高点击封面                    长文封面 / 正文插图 / 3:4 干货贴图
    validate_cover.py 校验                  validate_visual.py 校验
```

更完整的上下游输入输出交接与本机软链同步方式，见 [docs/workflow-map.md](docs/workflow-map.md)。

## 两套视觉 Skill 的分工边界

选视觉 Skill 时，先看内容目的，再看比例和平台。

| 对比维度 | `yanming-cover-system` | `yanming-editorial-visual-system` |
|---|---|---|
| 核心目的 | 信息流停留与点击，建立高辨识度封面视觉锤 | 辅助长文阅读、解释概念结构、沉淀系列视觉 |
| 典型资产 | 小红书 / 抖音 / 视频号 3:4 流量封面 | X Article / 公众号头图、正文插图、对比/流程图、3:4 干货贴图 |
| 画幅策略 | 严格精确 3:4（默认 1080×1440 px） | 多比例响应式重排（5:2 / 2.35:1 / 16:10 / 16:9 / 1:1 / 4:5 / 3:4） |
| 3:4 归属 | 信息流高点击封面（真人出镜或巨物视觉锤 + 笔刷大字） | 干货信息图、观点贴图卡片、正文竖版结构图 |
| 默认色彩 | 酸性绿 `#B7FF00` + 干净白 + 深蓝黑（允许显式覆写主色） | 3 套可选 `style_lock` 预设（杂志编辑 / 工程蓝图 / 暗底精密仪器） |
| 信息密度 | 极低，1 秒读清 1 个强钩子 | 低到中低，讲清 1 个观点或 1 组结构关系 |
| 校验脚本 | `validate_cover.py`（PNG/JPEG/WebP + 动态安全区） | `validate_visual.py`（PNG/JPEG/WebP + 预设与比例容差校验） |

## 安装指南

### 方式一：使用 `npx skills`（推荐）

一行命令安装全部 4 个 Skill，或只挑需要的单个 Skill：

```bash
# 安装全部
npx skills add realYanming/yanming-skills

# 按需安装单个 Skill
npx skills add realYanming/yanming-skills --skill yanming-voice-zh
```

### 方式二：Git 克隆 + 本机软链（主力自用推荐）

把本仓库克隆到固定目录作为唯一真相源，再软链到各个 AI 客户端的 `skills/` 目录，后续只需 `git pull` 即可全端同步：

```bash
git clone https://github.com/realYanming/yanming-skills.git ~/src/yanming-skills
```

按你使用的客户端执行对应软链（以 `yanming-voice-zh` 为例，4 个 Skill 可用循环批量建立）：

```bash
REPO="$HOME/src/yanming-skills/skills"

# 通用 Agent 目录（Orca / Antigravity 等）
mkdir -p ~/.agents/skills
for s in yanming-hot-pick yanming-voice-zh yanming-cover-system yanming-editorial-visual-system; do
  ln -sfn "$REPO/$s" "$HOME/.agents/skills/$s"
done

# Codex
mkdir -p ~/.codex/skills
for s in yanming-hot-pick yanming-voice-zh yanming-cover-system yanming-editorial-visual-system; do
  ln -sfn "$REPO/$s" "$HOME/.codex/skills/$s"
done

# Claude Code
mkdir -p ~/.claude/skills
for s in yanming-hot-pick yanming-voice-zh yanming-cover-system yanming-editorial-visual-system; do
  ln -sfn "$REPO/$s" "$HOME/.claude/skills/$s"
done

# WorkBuddy
mkdir -p ~/.workbuddy/skills
for s in yanming-hot-pick yanming-voice-zh yanming-cover-system yanming-editorial-visual-system; do
  ln -sfn "$REPO/$s" "$HOME/.workbuddy/skills/$s"
done
```

注意：如果目标位置已有旧版非软链文件夹，先手动备份或移走，再运行 `ln -sfn`。详细排查步骤见 [docs/workflow-map.md](docs/workflow-map.md)。

## 零依赖本地校验脚本

3 个校验脚本均仅依赖 Python 3 标准库，无需安装任何第三方包：

```bash
# 1. 中文去 AI 味、标点红线与段落节奏检查
python3 skills/yanming-voice-zh/scripts/style_guard.py path/to/draft.md --json

# 2. 3:4 社交封面尺寸、比例与动态像素安全区检查（支持 PNG / JPEG / WebP）
python3 skills/yanming-cover-system/scripts/validate_cover.py path/to/cover.png

# 3. 跨平台文章封面与插图比例、预设与布局族检查（支持 PNG / JPEG / WebP）
python3 skills/yanming-editorial-visual-system/scripts/validate_visual.py path/to/hero.png --preset x_article
```

## 目录结构

```text
yanming-skills/
├── README.md
├── LICENSE
├── .gitignore
├── docs/
│   └── workflow-map.md
└── skills/
    ├── yanming-hot-pick/
    ├── yanming-voice-zh/
    ├── yanming-cover-system/
    └── yanming-editorial-visual-system/
```

## 开源协议

MIT License. Copyright (c) 2026 Yanming.
