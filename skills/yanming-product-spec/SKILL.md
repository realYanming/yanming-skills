---
name: yanming-product-spec
description: "Distill a vague product idea or legacy redesign into a crisp one-page MVP spec before writing code. Locks single target user and core problem, Must/Later/Never scope with explicit Non-Goals, 7 edge-state categories, minimal analytics/privacy/growth hooks, and actionable acceptance criteria validated by validate_spec.py. 中文触发词：产品规格、一页纸PRD、1页纸规格、MVP范围、边界态、状态机定锚、开工前定锚、需求收口、Non-Goals、防膨胀、产品设计规格。"
---

# Yanming Product Spec

在写第一行代码或启动旧项目重构前，把模糊想法压成 1 页可执行的 MVP 规格书，锁死边界、交互主路径和非理想状态，避免 Vibe Coding 越聊越胖。

## 职责边界

- **只做**：单一问题与目标用户收口、MVP 范围切分（Must / Later / Never 与 Non-Goals）、7 类非理想路径状态机定锚、最小埋点与隐私/轻增长预留、验收标准与下一步任务拆分。
- **不做**：直接编写业务代码、绘制完整高保真视觉稿、写完页面后的 UI 视觉走查（交付后走查交 `yanming-ui-craft-qa`）、对外营销内容撰写（交 `yanming-content-repurpose`）。

## 输入约定（解耦优先）

1. 直接接受用户在对话中描述的想法、痛点、旧项目截图或草稿文档；若需求极模糊，一次只追问最关键的 1 到 2 个问题（目标用户是谁、最小可用结果是什么）。
2. 不依赖私有路径；用户指定落盘路径时按 [templates/one-page-spec.md](templates/one-page-spec.md) 写入，未指定路径时直接在对话中输出完整 1 页纸规格。

## 默认预设 / 可覆盖

- **产品形态默认**：单人或小团队可快速验证的 Web 应用、浏览器插件、桌面端工具或交互 Demo（团队协作项目可覆盖扩展）。
- **克制原则**：一页纸只解决 1 个核心问题，主路径不超过 3 到 5 步，明确把「以后再做」挡在首版之外。
- **语言规范**：短句、具体、可验证，禁止空洞形容词和未填写占位符（如 `TBD`、`TODO`、`[待补充]`）。

## 按需读取参考资料

- MVP 范围切分与防膨胀规则（Must / Later / Never）：[references/mvp-scoping-rules.md](references/mvp-scoping-rules.md)
- 7 类非理想路径状态机检查矩阵：[references/edge-states-matrix.md](references/edge-states-matrix.md)
- 可复制落盘的 1 页纸规格模板：[templates/one-page-spec.md](templates/one-page-spec.md)
- 完整端到端范例（独立效率工具规格书）：[references/worked-example.md](references/worked-example.md)

## 核心 5 步工作流

### 第 1 步：澄清核心痛点与单一目标用户

先把对象和场景缩到最小，不写「所有对效率感兴趣的人」：

- **单一目标用户**：明确角色、使用设备与高频触发场景。
- **单一核心痛点**：用 1 句话写清用户当下在哪一步卡住、损失了什么时间或准确度。
- **核心主路径**：用 3 到 5 步写出「打开 → 完成核心动作 → 拿到可见结果」的最短路径。

### 第 2 步：划死 MVP 范围与 Non-Goals

按 [references/mvp-scoping-rules.md](references/mvp-scoping-rules.md) 强制拆成三栏，防止开发过程中不断加料：

- **Must（本版必做）**：砍掉就无法完成主路径的最小集合，原则上不超过 5 条。
- **Later（验证后再做）**：有价值但首版不需要的功能（如云端同步、团队权限、复杂自定义）。
- **Never / Non-Goals（本版明确不做）**：写清产品边界和主动放弃的方向，给编码 Agent 一条不可越过的防膨胀红线。

### 第 3 步：补齐 7 类非理想路径状态机

按 [references/edge-states-matrix.md](references/edge-states-matrix.md) 逐项定锚非理想画面，至少明确触发条件、界面反馈与恢复动作：

1. **Empty（空态 / 首次打开）**：0 条数据或首次进入时给什么引导动作，避免大白屏。
2. **Loading（加载与超时）**：超过 300ms 的骨架或进度反馈，以及超时后的取消或重试入口。
3. **Error（断网 / 接口错）**：人话报错原因、保留用户输入不丢失、给出明确重试路径。
4. **Boundary（极长文本 / 0 条 / 大数据量）**：截断与换行规则、列表上限、防布局顶破约束。
5. **Permissions（权限拒绝）**：剪贴板、通知、相机、插件主机权限被拒时的降级提示与引导。
6. **Offline / Storage（离线与存储限额）**：本地存储写满、离线状态或配额用尽时的只读/提示策略。
7. **Undo / Recovery（误操作恢复）**：删除、批量覆盖或重置操作是否提供撤销条或二次确认。

若某类状态确实不适用于当前形态（例如纯离线工具无接口权限），必须在表中显式写明「不适用及原因」，不得留空。

### 第 4 步：预埋数据、隐私与轻增长钩子

- **最小必要埋点表**：只埋 3 到 5 个能验证核心价值的事件（如首次完成主路径、报错触发、导出/复用），不滥采无关行为。
- **隐私与权限最小化**：列明数据存在本地还是远端、申请哪些最小权限、用户如何清空或导出数据。
- **零打扰轻增长预留**：按产品属性预留不打断主流程的自然出口（如带干净水印或署名的结果导出、一键分享链接、后续 Pro 或合规推荐位），无则标明暂不引入。

### 第 5 步：验收清单、任务拆分与脚本校验

1. 给出 5 到 8 条二元可测的 **验收标准**（每条都能回答「通过 / 未通过」）。
2. 拆出 **1 到 3 个下一步执行任务**，便于直接开编码窗口逐段推进。
3. 落盘 Markdown 后，运行本地零依赖脚本验证结构完整性与占位符清零：

```bash
python3 scripts/validate_spec.py path/to/spec.md
python3 scripts/validate_spec.py path/to/spec.md --json
```

脚本返回 `0` 才算定锚完成；业务界面完成后，交由 `yanming-ui-craft-qa` 执行设计师级走查。
