# 7 Skill 双链路协作图与多客户端同步指南

这份文档说明「自媒体运营 5 环」与「产品设计 2 环」两条工作流如何首尾衔接，以及如何在本机多个 AI 客户端之间维持唯一真相源。

## 一、链路 A：自媒体运营 5 环协作

### 环节 1：选题筛选与分流（`yanming-hot-pick`）

- **输入**：对话里直接贴出的候选列表、指定文件，或工作区按约定存放的 `media-studio/01-选题库/` 日文件与闪念池。
- **处理**：
  1. 判定属于时效热点还是常青实战，自动切换权重卡。
  2. 五维打分排序，划定晋升 / 备选 / 保留。
  3. 判定来源三分型（趋势事件 / 工具产品 / 观点判断）与主载体，判断是否适合「一鱼多吃」。
  4. 执行 3 条独立硬拦截：真实性边界、72h 同主题防撞、个人判断不可缺席。
- **输出**：结构化选题决策卡，把核心判断、证据线索、主载体与衍生顺序交给下一环。

### 环节 2：母稿起草与一鱼多吃拆解（`yanming-content-repurpose`）

- **输入**：环节 1 的选题决策卡、实测记录、零散笔记或旧草稿（不硬编码私有路径，工作区存在 `media-studio/02-母稿与脚本/` 时可按需参考）。
- **处理**：
  1. 先建三类事实账本（官方事实 / 二手数据 / 个人观察），锁定单一核心判断。
  2. 产出 1 份 4 段骨架精炼母稿。
  3. 按需求或自动推荐拆解为目标载体：公众号/X 长文（带显式视觉插槽）、X Thread、小红书/公众号 3:4 贴图页纲、45–60 秒短视频口播与分镜表。
  4. 执行「封面管停留、标题管点击、开头管留下」防重复检查，给 3 组不同切入角的包装方案。
- **输出**：结构化母稿、多平台分发成品、视觉插槽清单与 3 组防重复包装组合。

### 环节 3：终稿去 AI 味与红线扫描（`yanming-voice-zh`）

- **输入**：环节 2 产出的各平台成稿，或任意中文初稿与 AI 草稿。
- **处理**：
  1. 按目标载体对照 `references/format-matrix.md` 微调节奏。
  2. 按 6 条底层原则与 7 步流程清理空转句式、空洞形容词与升华结尾。
  3. 运行 `python3 skills/yanming-voice-zh/scripts/style_guard.py <draft.md>`，排查违禁短语、中文感叹号、破折号、超 4 句长段及近期骨架撞车。
  4. 通过 30 秒发布前自检。
- **输出**：达到发布标准的最终正文、口播逐字稿、贴图文案与定稿标题。

### 环节 4 & 5：双视觉生产与自动校验

拿到定稿标题、贴图页纲与长文视觉插槽后，按内容目的分流：

- **走 `yanming-cover-system`**：
  - 场景：小红书、抖音、视频号主页等 3:4 信息流高点击封面。
  - 流程：自动路由 5 种真人构图或 2 种无真人构图 → 出图或生成完整提示词 → 运行 `python3 skills/yanming-cover-system/scripts/validate_cover.py <image>` 检查精确 3:4 与动态像素安全区 → 按 `qa-rubric.md` 过检交付。
- **走 `yanming-editorial-visual-system`**：
  - 场景：X Article 5:2 头图、公众号 2.35:1 头图、正文 16:10 插图、3:4 干货信息图与观点贴图卡片。
  - 流程：直接读取环节 2 标注的视觉插槽或贴图页纲 → 生成 `output_spec` 与 `style_lock` → 按目标比例响应式重排 → 运行 `python3 skills/yanming-editorial-visual-system/scripts/validate_visual.py <image> --preset <preset>` 检查比例与布局族 → 按 `qa-checklist.md` 过检交付。

## 二、链路 B：产品设计 2 环协作

### 环节 1：开工前 1 页纸 MVP 定锚（`yanming-product-spec`）

- **输入**：模糊产品想法、个人痛点观察、旧项目重构目标或现有页面截图。
- **处理**：
  1. 收口单一目标用户、单一核心痛点与 3 到 5 步最短主路径。
  2. 用 Must / Later / Never 划死首版范围，显式写清 Non-Goals 挡住开发膨胀。
  3. 补齐 7 类非理想路径状态机（空态、加载与超时、报错、边界数据、权限拒绝、离线/存储限额、误操作恢复）。
  4. 预埋最小必要埋点、隐私权限声明与零打扰轻增长出口，给出二元验收标准与 1 到 3 个下一步开发任务。
  5. 运行 `python3 skills/yanming-product-spec/scripts/validate_spec.py <spec.md>` 确认章节齐备、核心 3 态完整且无占位符残留。
- **输出**：通过脚本校验的 1 页纸可执行规格书，直接交给编码实现。

### 环节 2：交付前设计师级界面走查（`yanming-ui-craft-qa`）

- **输入**：页面跑起来后的运行截屏、本地预览页或关键前端组件源码（明确目标设备视口与走查范围）。
- **处理**：
  1. 先过 10 大 AI 模板病灶快筛，拦截紫蓝霓虹、米白浅红套壳、无节制重阴影、卡片套娃、Emoji 当图标、按钮打架与假数据堆砌。
  2. 跑 6 维度 100 分制量化打分（视觉层级 25、排版间距 20、色彩质感 20、交互微状态 15、边界承压 10、首次体验与微文案 10）。
  3. 执行「≥ 80 分且零 Hard Fail」放行闸门；未通过时按 P0 / P1 / P2 输出精确到 px、色值、文案和状态的修改清单。
- **输出**：分级走查报告与可执行整改方案；修改完成后复拍截屏复核放行。

### 两条链路的跨线回流

用链路 B 做完一个轻量工具、插件或交互 Demo 后，把真实开发记录、前后对比截屏和踩坑复盘直接送入链路 A 的 `yanming-hot-pick`（自动触发常青实战权重）→ `yanming-content-repurpose`，即可一鱼多吃沉淀为长文、贴图与演示短视频。

## 三、多客户端本机软链同步指南

建议把 `yanming-skills` 放在一个固定本地路径（例如 `~/src/yanming-skills`），其他客户端目录只放符号链接，不保留重复拷贝。

### 各客户端常见 Skill 目录

| 客户端 | 常见本地目录 |
|---|---|
| 通用标准目录（Orca / Antigravity / `npx skills`） | `~/.agents/skills/` |
| Codex | `~/.codex/skills/` |
| Claude Code | `~/.claude/skills/` |
| WorkBuddy | `~/.workbuddy/skills/` |

### 一键建立或刷新全部 7 个 Skill 的软链

```bash
REPO="$HOME/src/yanming-skills/skills"
SKILLS=(
  yanming-hot-pick
  yanming-content-repurpose
  yanming-voice-zh
  yanming-cover-system
  yanming-editorial-visual-system
  yanming-product-spec
  yanming-ui-craft-qa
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
2. 用下面的命令确认全部 7 个软链都指向同一份源码且没有断链：

```bash
ls -la ~/.agents/skills ~/.codex/skills ~/.claude/skills ~/.workbuddy/skills | grep yanming-
```

3. 如果某个客户端缓存了 Skill 列表，重启客户端或重新加载工作区即可生效。
