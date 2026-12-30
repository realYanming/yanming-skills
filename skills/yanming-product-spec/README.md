# Yanming Product Spec

面向独立开发者、设计师与产品人的 1 页纸 MVP 定锚 Skill。在写代码或重构旧项目之前，把模糊想法收敛为清晰的单一问题、Must/Later/Never 范围边界、7 类非理想路径状态机、最小埋点与验收标准，并用内置脚本做完整性检查。

## 核心能力

- **单一问题收口**：强制限定单一目标用户、单一核心痛点与 3 到 5 步最短主路径，避免首版做成大杂烩。
- **Must / Later / Never 防膨胀**：显式列出 Non-Goals，提前堵住 AI 编程顺手加多余设置页和无关功能的习惯。
- **7 类边界态状态机**：必查空态、加载与超时、报错、极长/大数据边界、权限拒绝、离线/存储限额与误操作恢复，告别「只有理想截图能看」。
- **轻量化数据与隐私声明**：内置最小必要埋点、权限最小化与零打扰分享/导出预留位。
- **零依赖校验脚本**：`scripts/validate_spec.py` 检查必需章节、三大核心状态（空态 / 加载态 / 报错态）覆盖率，以及是否残留 `TBD`、`TODO`、`[待补充]` 等未填写占位符，支持 `--json` 输出。

## 目录结构

```text
yanming-product-spec/
├── SKILL.md                          # 5 步定锚流程与交付要求
├── README.md                         # 说明文档
├── agents/
│   └── openai.yaml                   # 客户端元数据
├── references/
│   ├── mvp-scoping-rules.md          # Must/Later/Never 切分原则与防膨胀红线
│   ├── edge-states-matrix.md         # 7 类非理想路径状态机检查表
│   └── worked-example.md             # 独立效率工具完整 1 页纸规格示例
├── templates/
│   └── one-page-spec.md              # 可直接复制落盘的 1 页纸模板
└── scripts/
    └── validate_spec.py              # 零依赖 Python 3 规格完整性校验脚本
```

## 运行校验脚本

```bash
# 人类可读校验报告
python3 scripts/validate_spec.py path/to/spec.md

# JSON 结构化输出（便于 Agent 自动复检）
python3 scripts/validate_spec.py path/to/spec.md --json
```

## 上下游协作

- 开工前产品定锚与防膨胀：本 Skill（`yanming-product-spec`）
- 页面写完后的界面走查与细改：`yanming-ui-craft-qa`
- 上线后做复盘文章、贴图或演示视频：`yanming-hot-pick` → `yanming-content-repurpose`
