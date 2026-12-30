# Worked Example (End-to-End)

This worked example walks through a complete pass from an AI product article excerpt to `Brief`, `output_spec`, `style_lock`, final generation prompt, exclusions, and a responsive `3:4` card adaptation.

## 1. Source Article Excerpt

> 12 月 14 号，Anthropic 给 Claude 移动端上了自定义主屏幕小组件（Beta，仅限 Pro、Max、Ultra）。演示都在讲「一句话生成小组件」，但官方文档里的三个数字才决定了真实可用边界：刷新频率是 15 到 60 分钟一次，连续 7 天不打开 App 就停更，每个小组件每天最多向 Claude 问 30 次。更常被忽略的是计费：生成、修改，以及小组件后台自动刷新，全算进套餐用量。

User request: "给这段做一张正文机制拆解插图，另外再给小红书做一张 3:4 干货卡片，保持同一套冷静工程风。"

## 2. Visual Brief

- **Core thesis**: 生成小组件已经很便宜，真正决定可用性的是 3 条刷新/额度边界与后台扣费机制。
- **Asset types**:
  1. Primary: `inline_illustration` (`editorial_landscape`, 16:10, `1600x1000`)
  2. Responsive variant: `editorial_infographic` (`portrait_3_4` / `xhs_card`, 3:4, `1080x1440`)
- **Primary title**: 「Claude 小组件的 4 条真实边界」
- **Structure**: 1 central abstract mobile widget node connected cleanly to 4 parallel constraint cards (刷新间隔 / 停更条件 / 每日上限 / 用量计费).
- **Fact boundary (strictly from source)**:
  - Product: Claude（iOS / iPadOS / Android，Beta，仅限 Pro / Max / Ultra）
  - Verified numbers: `15–60 分钟` 刷新一次；连续 `7 天` 不打开 App 停更；每天最多 `30 次`；生成、修改与后台刷新均计入套餐用量。
  - No invented pricing, no fabricated iOS screenshots, no unverified benchmarks.

## 3. Output Spec & Style Lock

### Variant A: In-article `16:10` diagram

```yaml
output_spec:
  asset_type: inline_illustration
  platform: none
  aspect_ratio: "16:10"
  target_size: "1600x1000"
  layout_family: landscape
  safe_area:
    top: "7%"
    bottom: "7%"
    left: "6%"
    right: "6%"
  information_density: medium_low
  text_rendering_strategy: editable-overlay

style_lock:
  preset: engineering_blueprint
  background: "#EEF2F6 cool slate-blue with subtle 1px technical grid"
  primary_text: "#0F172A deep technical ink"
  secondary_text: "#475569 technical slate gray"
  accent: "#0284C7 restrained technical blue"
  grid_and_cards: "1px #CBD5E1 borders, 6px radius, crisp orthogonal connectors"
  lighting: "flat even technical drafting clarity"
```

### Variant B: Responsive `3:4` knowledge card (`xhs_card`)

```yaml
output_spec:
  asset_type: editorial_infographic
  platform: xhs_card
  aspect_ratio: "3:4"
  target_size: "1080x1440"
  layout_family: portrait
  safe_area:
    top: "7%"
    bottom: "9%"
    left: "8%"
    right: "8%"
  information_density: medium_low
  text_rendering_strategy: editable-overlay
```

## 4. Final Generation Prompt (Variant A, `16:10` Editable-Overlay Base)

```text
Create a clear editorial mechanism diagram at an exact 16:10 aspect ratio and target size 1600x1000 px. Design it natively as a landscape composition for placement inside a long-form AI product analysis article.

Explain this single idea: generating a custom mobile widget takes one prompt, while real-world usability is governed by four operational constraints.

Structure: split landscape schematic. Reserve the top 16% as a clean quiet title zone. On the left 34%, draw one restrained, clean abstract smartphone home-screen wireframe with one highlighted widget slot accented in #0284C7. On the right 56%, arrange four equal-weight horizontal modular specification cards stacked in a clean 2x2 grid, connected to the widget slot by crisp 1px orthogonal #94A3B8 routing lines and small circular #0284C7 anchor nodes. Each card contains a quiet typographic zone for one bold metric header and one short caption.

Text strategy: editable-overlay mode. Do NOT render Chinese characters, faux letters, numbers, or product logos inside the image. Leave crisp, unobstructed label-safe boxes inside the title zone and each of the four modular cards so exact Chinese copy ("Claude 小组件的 4 条真实边界", "15–60 分钟 / 非实时推送", "7 天 / 未打开即停更", "30 次 / 单组件每日上限", "全计入用量 / 后台刷新也扣") can be placed afterward as editable typography.

Art direction: engineering_blueprint preset. Cool light slate-blue background (#EEF2F6) with a faint technical hairline grid, crisp white-tinted card fills (#FFFFFF at 90% opacity) with 1px #CBD5E1 borders and 6px corner radius, zero heavy drop shadows, and restrained technical blue (#0284C7) limited strictly to the active widget frame and connector nodes.

Keep all graphical elements and label boxes strictly inside 6% left/right and 7% top/bottom safe margins. Designed natively for 16:10 with no cropping, stretching, or padding.
```

## 5. Concise Exclusions

```text
Exclude cream-and-blush prototype template colors, purple-blue neon gradients, glowing sci-fi particles, heavy drop shadows, fake iOS icons, fabricated UI menus, invented numbers, random English filler, distorted Chinese characters, emoji clusters, dense icon walls, and any aspect ratio other than 16:10.
```

## 6. Responsive Adaptation Notes for Variant B (`3:4`, `xhs_card`)

Do NOT crop the `16:10` diagram. Recompose using the exact same `engineering_blueprint` tokens:

- Top 18%: title zone (`Claude 小组件的 4 条真实边界`) + compact subtitle tag (`Beta · Pro / Max / Ultra`).
- Upper-middle 22%: compact horizontal abstract widget slot schematic centered across the width.
- Lower 48%: 4 vertical stacked specification cards (single column, equal height, 1px borders, bold metric on left, one-line explanation on right) linked downward by one vertical 1px spine in `#0284C7`.
- Bottom 9%: clear protected margin with zero footer clutter.

## 7. Validation Commands

```bash
python3 scripts/validate_visual.py outputs/claude-widget-16x10.png --preset editorial_landscape
python3 scripts/validate_visual.py outputs/claude-widget-3x4.png --preset xhs_card
```
