# 4 环协作链路与多客户端同步指南

这份文档说明 4 个 Skill 怎么首尾衔接，以及如何在本机多个 AI 客户端之间维持唯一真相源。

## 一、自媒体 × 设计 4 环协作链路

### 环节 1：选题筛选与分流（`yanming-hot-pick`）

- **输入**：你在对话里贴出的候选列表、指定文件，或工作区里按约定存放的 `media-studio/01-选题库/` 日文件与闪念池。
- **处理**：
  1. 判定属于时效热点还是常青实战，自动切换权重卡。
  2. 五维打分排序，划定晋升 / 备选 / 保留。
  3. 判定来源三分型（趋势事件 / 工具产品 / 观点判断）。
  4. 指定主载体（公众号/X 长文、3:4 小红书/公众号贴图、45–60 秒短视频、交互 Demo），并给出是否值得「一鱼多吃」的拆分顺序。
  5. 执行 3 条独立硬拦截：真实性边界、72h 同主题防撞、个人判断不可缺席。
- **输出**：结构化选题决策卡，直接把标题方向、开头钩子、主载体与封面方向交接给下一环。

### 环节 2：成稿撰写与去 AI 味（`yanming-voice-zh`）

- **输入**：环节 1 的选题方向、采访素材、实测记录或 AI 初稿。
- **处理**：
  1. 按目标载体查阅 `references/format-matrix.md` 调整节奏与结构。
  2. 按 6 条编辑原则与 7 步改写流程删去空转句式、空洞形容词与升华结尾。
  3. 运行 `python3 skills/yanming-voice-zh/scripts/style_guard.py <draft.md>`，自动排查黑名单句式、中文感叹号与破折号、超 4 句长段及近期句式撞车。
  4. 通过 30 秒发布前自检。
- **输出**：可发布的母稿、口播稿或贴图文案，以及已定稿的精确标题。

### 环节 3 & 4：双视觉生产与自动校验

拿到定稿标题和内容段落后，按目的分流到对应视觉 Skill：

- **走 `yanming-cover-system`**：
  - 场景：小红书、抖音、视频号主页等 3:4 信息流高点击封面。
  - 流程：自动匹配 5 种真人构图或无真人构图变体 → 出图或生成完整提示词 → 运行 `python3 skills/yanming-cover-system/scripts/validate_cover.py <image>` 检查精确 3:4、最低分辨率与动态安全区 → 按 `qa-rubric.md` 过检交付。
- **走 `yanming-editorial-visual-system`**：
  - 场景：X Article 5:2 头图、公众号 2.35:1 头图、正文 16:10 插图、3:4 干货信息图与观点贴图卡片。
  - 流程：提炼 Brief → 生成 `output_spec` → 选定 3 套 `style_lock` 预设之一或自定义风格 → 按目标画幅响应式重排（严禁裁切套用） → 运行 `python3 skills/yanming-editorial-visual-system/scripts/validate_visual.py <image> --preset <preset>` 检查比例与布局族 → 按 `qa-checklist.md` 过检交付。

### 典型「一鱼多吃」拆分顺序

1. 先用 `yanming-hot-pick` 锁定 1 个核心判断和 1 组可验证证据。
2. 用 `yanming-voice-zh` 写 1 篇母稿（长文或深度复盘），跑通 `style_guard.py`。
3. 按载体衍生：
   - 长文配图：`yanming-editorial-visual-system` 输出 5:2 / 2.35:1 头图 + 16:10 正文结构图。
   - 贴图卡片：`yanming-voice-zh` 压成短文案 + `yanming-editorial-visual-system` 输出 `portrait_3_4` 干货卡片。
   - 短视频：`yanming-voice-zh` 转成 45–60 秒口播稿 + `yanming-cover-system` 输出 3:4 高点击封面。

## 二、多客户端本机软链同步指南

建议把 `yanming-skills` 放在一个固定本地路径（例如 `~/src/yanming-skills`），其他客户端目录只放符号链接，不保留重复拷贝。

### 各客户端常见 Skill 目录

| 客户端 | 常见本地目录 |
|---|---|
| 通用标准目录（Orca / Antigravity / `npx skills`） | `~/.agents/skills/` |
| Codex | `~/.codex/skills/` |
| Claude Code | `~/.claude/skills/` |
| WorkBuddy | `~/.workbuddy/skills/` |

### 一键建立或刷新软链

```bash
REPO="$HOME/src/yanming-skills/skills"
SKILLS=(
  yanming-hot-pick
  yanming-voice-zh
  yanming-cover-system
  yanming-editorial-visual-system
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
2. 用下面的命令确认所有软链都指向同一份源码且没有断链：

```bash
ls -la ~/.agents/skills ~/.codex/skills ~/.claude/skills ~/.workbuddy/skills | grep yanming-
```

3. 如果某个客户端缓存了 Skill 列表，重启客户端或重新加载工作区即可生效。
