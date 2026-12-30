# 9 Skill 双链路协作图与多客户端同步指南

这份文档说明「自媒体运营 6 环」与「产品设计 3 环」两条完整工作流如何首尾衔接、互相回流，以及如何在本机多个 AI 客户端之间维持唯一真相源。

## 一、链路 A：自媒体运营 6 环（含周期复盘回流）

### 环节 1：选题筛选与分流（`yanming-hot-pick`）

- **输入**：对话里直接贴出的候选列表、指定文件、工作区按约定存放的 `media-studio/01-选题库/`，以及上一周期来自 `yanming-content-retro` 的权重或阈值调参建议。
- **处理**：判定时效热点或常青实战权重卡 → 五维打分排序 → 判定来源三分型与主载体 → 执行 3 条独立硬拦截（真实性边界、72h 同主题防撞、个人判断不可缺席）。
- **输出**：结构化选题决策卡，把核心判断、证据线索、主载体与衍生顺序交给下一环。

### 环节 2：母稿起草与一鱼多吃拆解（`yanming-content-repurpose`）

- **输入**：环节 1 的选题决策卡、实测记录、零散笔记或旧草稿（不硬编码私有路径，工作区存在 `media-studio/02-母稿与脚本/` 时可按需参考）。
- **处理**：建三类事实账本与单一判断 → 产出 4 段精炼母稿 → 原生拆解公众号/X 长文（带显式视觉插槽）、X Thread、小红书/公众号 3:4 贴图页纲、45–60 秒短视频分镜 → 输出 3 组防重复的封面/标题/开头包装。
- **输出**：结构化母稿、多平台分发成品、视觉插槽清单与 3 组包装组合。

### 环节 3：终稿去 AI 味与红线扫描（`yanming-voice-zh`）

- **输入**：环节 2 产出的各平台成稿、产品首发帖初稿，或任意中文初稿与 AI 草稿。
- **处理**：按目标体裁微调节奏 → 按 6 条原则与 7 步流程删除空转句式与升华结尾 → 运行 `python3 skills/yanming-voice-zh/scripts/style_guard.py <draft.md>` 扫雷 → 通过 30 秒发布前自检。
- **输出**：达到发布标准的最终正文、口播逐字稿、贴图文案与定稿标题。

### 环节 4 & 5：双视觉生产与自动校验

拿到定稿标题、贴图页纲与视觉插槽后，按内容目的分流：

- **走 `yanming-cover-system`**：小红书、抖音、视频号 3:4 信息流高点击封面，自动路由真人/无真人构图 → 运行 `validate_cover.py` 检查精确 3:4 与动态像素安全区 → 按 `qa-rubric.md` 过检。
- **走 `yanming-editorial-visual-system`**：X Article 5:2 头图、公众号 2.35:1 头图、正文 16:10 插图、3:4 干货贴图与商店说明图 → 按目标比例响应式重排 → 运行 `validate_visual.py --preset <preset>` 校验过检。

### 环节 6：发布数据复盘与策略反哺（`yanming-content-retro`）

- **输入**：周期内（7 天或 14 天，已沉淀满 24–48 小时）的真实发布台账（粘贴表格、Markdown 或 UTF-8 CSV）。
- **处理**：
  1. 清洗对齐四维标签与缺失字段说明，严禁补造未提供数据。
  2. 运行 `python3 skills/yanming-content-retro/scripts/analyze_retro.py <publish-log.csv>`，按平台与四维聚合浏览中位数、互动率与收藏率均值/中位数、完播率均值，并自动标记 `count < 3` 的小样本分组。
  3. 区分稳定信号与单条偶然爆款，收敛下周期 3 项可执行动作。
- **回流输出**：直接反哺调整 `yanming-hot-pick` 的常青/时效比例与晋升阈值、`yanming-content-repurpose` 的载体重心，以及两套视觉 Skill 的构图偏好，进入下一轮创作周期。

## 二、链路 B：产品设计 3 环（开工 → 走查 → 上线联动）

### 环节 1：开工前 1 页纸 MVP 定锚（`yanming-product-spec`）

- **输入**：模糊产品想法、个人痛点观察、旧项目重构目标或现有页面截图。
- **处理**：收口单一用户与最短主路径 → 用 Must / Later / Never 与显式 Non-Goals 挡住开发膨胀 → 补齐 7 类非理想路径状态机 → 预埋最小埋点与隐私边界 → 运行 `python3 skills/yanming-product-spec/scripts/validate_spec.py <spec.md>` 校验通过。
- **输出**：通过脚本校验的 1 页纸规格书，直接交给编码实现。

### 环节 2：交付前设计师级界面走查（`yanming-ui-craft-qa`）

- **输入**：页面跑起来后的运行截屏、本地预览页或关键前端组件源码（明确设备视口与走查范围）。
- **处理**：过 10 大 AI 模板病灶快筛 → 跑 6 维度 100 分制量化评分 → 执行「≥ 80 分且零 Hard Fail」放行线 → 按 P0 / P1 / P2 输出精确到 px、色值、文案与状态的修改清单并复检。
- **输出**：走查通过的界面成品，交接进入发布准备。

### 环节 3：上线物料与商店包装（`yanming-launch-kit`）

- **输入**：仓库真实文件（`README.md`、`package.json`、`manifest.json`、`CHANGELOG.md`）与已通过走查的成品截图。
- **处理**：提取真实产品事实账本 → 定锚一句话高转化定位 → 产出 GitHub README 首屏价值块与 Chrome Web Store / Product Hunt 文案（含权限隐私合规自检） → 产出 5 张核心卖点截图分镜与 20–30 秒静音可读 Demo 录屏提纲 → 核对零打扰轻转化入口并起草多平台首发帖。
- **跨线联动**：首发帖交 `yanming-voice-zh`（`style_guard.py`）定稿，封面与商店配图联动 `yanming-cover-system` / `yanming-editorial-visual-system`，上线后的推广数据与开发复盘回流链路 A（`yanming-hot-pick` 与 `yanming-content-retro`）。

## 三、多客户端本机软链同步指南

建议把 `yanming-skills` 放在一个固定本地路径（例如 `~/src/yanming-skills`），其他客户端目录只放符号链接，不保留重复拷贝。

### 各客户端常见 Skill 目录

| 客户端 | 常见本地目录 |
|---|---|
| 通用标准目录（Orca / Antigravity / `npx skills`） | `~/.agents/skills/` |
| Codex | `~/.codex/skills/` |
| Claude Code | `~/.claude/skills/` |
| WorkBuddy | `~/.workbuddy/skills/` |

### 一键建立或刷新全部 9 个 Skill 的软链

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
TARGETS=(
  "$HOME/.agents/skills"
  "$HOME/.codex/skills"
  "$HOME/.claude/skills"
  "$HOME/.workbuddy/skills"
)

for dir in "${TARGETS[@]}"; do
  mkdir -p "$dir"
  for s in "${SKILLS[@]}"; do
    if [ -d "$dir/$s" ] && [ ! -L "$dir/$s" ]; then
      echo "跳过非软链旧目录，请先备份再迁移: $dir/$s"
      continue
    fi
    ln -sfn "$REPO/$s" "$dir/$s"
  done
done
```

### 日常更新与核验

1. 拉取或修改规则只改 `~/src/yanming-skills`。
2. 用下面的命令确认全部 9 个软链都指向同一份源码且没有断链：

```bash
ls -la ~/.agents/skills ~/.codex/skills ~/.claude/skills ~/.workbuddy/skills | grep yanming-
```

3. 如果某个客户端缓存了 Skill 列表，重启客户端或重新加载工作区即可生效。
