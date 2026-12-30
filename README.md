# yanming-skills

面向「产品设计 × AI 工作流 × Vibe Coding」创作者的 9 Skill 双链路工作流套件，由「自媒体运营 6 环」与「产品设计 3 环」组成。

这套仓库按「通用方法论引擎 + 默认可覆盖预设」组织。你可以直接按默认配置跑通两条完整主线，也可以只替换个人定位、语气覆写、品牌主色或产品形态，把它套到自己的工作体系里。所有 Skill 均遵循标准 Agent Skills 目录格式，兼容 Orca、Antigravity、Claude Code、Codex、WorkBuddy 与 `npx skills`。

## 包含的 9 个 Skill

### 一、自媒体运营链路（6 个）

| 环节 | Skill | 职责 | 内置脚本 |
|---|---|---|---|
| 1. 选题与分流 | [yanming-hot-pick](skills/yanming-hot-pick/SKILL.md) | 候选池五维打分、常青权重豁免、来源三分型、一鱼多吃载体路由与 3 条硬拦截 | 无 |
| 2. 母稿与多平台拆解 | [yanming-content-repurpose](skills/yanming-content-repurpose/SKILL.md) | 事实账本锁定、精炼母稿起草、长文/X Thread/3:4 贴图页纲/60 秒口播分镜拆解与防重复包装 | 无 |
| 3. 去 AI 味与红线审校 | [yanming-voice-zh](skills/yanming-voice-zh/SKILL.md) | 中文去 AI 味规范、5 类体裁微调矩阵、7 步改写流程与发布前 30 秒自检 | `scripts/style_guard.py` |
| 4. 信息流高点击封面 | [yanming-cover-system](skills/yanming-cover-system/SKILL.md) | 精确 3:4 社交封面系统、5 种真人与 2 种无真人构图、默认酸性绿预设与安全区校验 | `scripts/validate_cover.py` |
| 5. 长文与编辑视觉 | [yanming-editorial-visual-system](skills/yanming-editorial-visual-system/SKILL.md) | 跨平台文章头图、正文插图、干货信息图与 3:4 贴图卡片、响应式构图重排 | `scripts/validate_visual.py` |
| 6. 发布数据复盘反哺 | [yanming-content-retro](skills/yanming-content-retro/SKILL.md) | 跨平台指标归一化、四维交叉归因、小样本防误判与下周期上游调参反哺 | `scripts/analyze_retro.py` |

### 二、产品设计链路（3 个）

| 环节 | Skill | 职责 | 内置脚本 |
|---|---|---|---|
| 1. 开工前 1 页纸定锚 | [yanming-product-spec](skills/yanming-product-spec/SKILL.md) | 单一问题收口、Must/Later/Never 与 Non-Goals 防膨胀、7 类边界态状态机与验收清单 | `scripts/validate_spec.py` |
| 2. 交付前界面走查 | [yanming-ui-craft-qa](skills/yanming-ui-craft-qa/SKILL.md) | 12 年 UI/UX 视角走查、10 大 AI 套壳病灶拦截、6 维度 100 分制与 P0/P1/P2 精确改法 | 无 |
| 3. 上线物料与商店包装 | [yanming-launch-kit](skills/yanming-launch-kit/SKILL.md) | 真实事实提取、一句话定位、README/商店页与权限合规、5 图分镜与 25s 录屏提纲、首发帖 | 无 |

## 全景协作流程图

```text
【链路 A：自媒体运营 6 环（含复盘回流）】
         ┌──────────────────────────────────────────────────────────────┐
         │               （周期复盘调参反哺权重、载体重心与封面策略）        │
         ▼                                                              │
[1] yanming-hot-pick            五维打分 + 常青豁免 + 来源三分型 + 3 条硬拦截
         │
         ▼
[2] yanming-content-repurpose   事实账本 + 母稿 → 拆长文/Thread/3:4 页纲/60s 分镜 + 防重复包装
         │
         ▼
[3] yanming-voice-zh            去 AI 味改写 → style_guard.py 自动扫雷
         │
         ├───────────────────────────────────────────┐
         ▼                                           ▼
[4] yanming-cover-system                    [5] yanming-editorial-visual-system
    3:4 信息流高点击封面                        长文头图 / 正文插图 / 3:4 干货贴图
    validate_cover.py 校验                      validate_visual.py 校验
         │                                           │
         └─────────────────────┬─────────────────────┘
                               ▼
[6] yanming-content-retro       四维归因 + 小样本防误判 → analyze_retro.py 统计 ──┘


【链路 B：产品设计 3 环（上线后联动链路 A 首发与复盘）】
模糊想法 / 旧项目重构
        │
        ▼
[1] yanming-product-spec        1 页纸 MVP 规格 + Non-Goals + 7 类边界态 → validate_spec.py
        │
        ▼
    （编码实现与本地运行）
        │
        ▼
[2] yanming-ui-craft-qa         10 大套壳闸门 + 6 维度 100 分走查（≥80 且零 Hard Fail 放行）
        │
        ▼
[3] yanming-launch-kit          README / 商店页与权限合规 + 5 图分镜/25s 录屏 + 多平台首发帖
        │
        └─────────▶（首发帖交 yanming-voice-zh / 视觉 Skill，上线复盘回流链路 A）
```

更完整的上下游输入输出交接与本机软链同步方式，见 [docs/workflow-map.md](docs/workflow-map.md)。

## 选型速查表

按你手头正在做的事直接选对应 Skill：

| 当前场景 | 先用哪个 Skill | 备注 |
|---|---|---|
| 有一堆热点、闪念或复盘想法，拿不准先做哪条 | `yanming-hot-pick` | 给出分数、判级、主载体与 3 条硬拦截结果 |
| 选题已定，要把笔记变成母稿并一鱼多吃拆到多平台 | `yanming-content-repurpose` | 输出母稿、多平台版本、视觉插槽与 3 组防重复包装 |
| 已有中文初稿或 AI 草稿，想去掉 AI 腔和油腻句式 | `yanming-voice-zh` | 配合 `style_guard.py` 扫描违禁句式与标点红线 |
| 要做小红书 / 抖音 / 视频号 3:4 高点击流量封面 | `yanming-cover-system` | 强调 1 秒缩略图视觉锤，默认酸性绿 `#B7FF00`（可覆写） |
| 要做公众号/X 头图、正文插图、对比图或 3:4 干货贴图 | `yanming-editorial-visual-system` | 3 套 `style_lock` 预设，多比例响应式重排 |
| 发了一周或两周内容，想用真实后台数据复盘调策略 | `yanming-content-retro` | 配合 `analyze_retro.py` 跑四维归因与小样本防误判 |
| 准备写一个新工具/插件/Demo，开工前想先收口需求 | `yanming-product-spec` | 用 1 页纸锁死 Non-Goals 与 7 类边界态，配合 `validate_spec.py` |
| 页面或插件已经跑起来了，但一眼像粗糙 AI 模板 | `yanming-ui-craft-qa` | 先拦 10 大套壳病灶，再给精确到 px/色值/文案的改法 |
| 产品已经通过走查，准备做 README、商店页、截图与首发帖 | `yanming-launch-kit` | 提取真实仓库事实，产出商店合规文案、5 图分镜与 25s 录屏提纲 |

### 两套视觉 Skill 的快速边界

选视觉 Skill 时先看目的，再看比例：`yanming-cover-system` 专注信息流停留与点击（严格 3:4 视觉锤封面）；`yanming-editorial-visual-system` 专注长文阅读、概念结构解释与 3:4 干货贴图卡片（覆盖 5:2 / 2.35:1 / 16:10 / 1:1 / 3:4 响应式重排）。

## 安装指南

### 方式一：使用 `npx skills`（推荐）

一行命令安装全部 9 个 Skill，或按需安装单个 Skill：

```bash
# 安装全部 9 个 Skill
npx skills add realYanming/yanming-skills

# 按需安装单个 Skill
npx skills add realYanming/yanming-skills --skill yanming-launch-kit
npx skills add realYanming/yanming-skills --skill yanming-content-retro
```

### 方式二：Git 克隆 + 本机软链（主力自用推荐）

把本仓库克隆到固定目录作为唯一真相源，再软链到各个 AI 客户端的 `skills/` 目录，后续只需 `git pull` 即可全端同步：

```bash
git clone https://github.com/realYanming/yanming-skills.git ~/src/yanming-skills
```

循环批量覆盖全部 9 个 Skill：

```bash
REPO="$HOME/src/yanming-skills/skills"
SKILLS=(
  yanming-hot-pick
  yanming-content-repurpose
  yanming-voice-zh
  yanming-cover-system
  yanming-editorial-visual-system
  yanming-content-retro
  yanming-product-spec
  yanming-ui-craft-qa
  yanming-launch-kit
)

for dir in "$HOME/.agents/skills" "$HOME/.codex/skills" "$HOME/.claude/skills" "$HOME/.workbuddy/skills"; do
  mkdir -p "$dir"
  for s in "${SKILLS[@]}"; do
    ln -sfn "$REPO/$s" "$dir/$s"
  done
done
```

注意：如果目标位置已有旧版非软链文件夹，先手动备份或移走，再运行 `ln -sfn`。详细排查步骤见 [docs/workflow-map.md](docs/workflow-map.md)。

## 零依赖本地校验与分析脚本

仓库内置 5 个脚本，均仅依赖 Python 3 标准库，无需安装任何第三方包：

```bash
# 1. 中文去 AI 味、标点红线与段落节奏检查
python3 skills/yanming-voice-zh/scripts/style_guard.py path/to/draft.md --json

# 2. 3:4 社交封面尺寸、比例与动态像素安全区检查（支持 PNG / JPEG / WebP）
python3 skills/yanming-cover-system/scripts/validate_cover.py path/to/cover.png

# 3. 跨平台文章封面与插图比例、预设与布局族检查（支持 PNG / JPEG / WebP）
python3 skills/yanming-editorial-visual-system/scripts/validate_visual.py path/to/hero.png --preset x_article

# 4. 1 页纸 MVP 规格完整性、核心状态机覆盖与未填占位符检查
python3 skills/yanming-product-spec/scripts/validate_spec.py path/to/spec.md --json

# 5. 发布台账 CSV 四维归因、衍生比率统计与小样本防误判分析
python3 skills/yanming-content-retro/scripts/analyze_retro.py path/to/publish-log.csv --json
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
    ├── yanming-content-repurpose/
    ├── yanming-voice-zh/
    ├── yanming-cover-system/
    ├── yanming-editorial-visual-system/
    ├── yanming-content-retro/
    ├── yanming-product-spec/
    ├── yanming-ui-craft-qa/
    └── yanming-launch-kit/
```

## 开源协议

MIT License. Copyright (c) 2026 Yanming.
