# Editorial Visual Language

Use this reference to pick a concrete `style_lock` preset or preserve consistency across an article or multi-ratio series.

## Default character

- Keep visuals crisp, legible, high-contrast, and purpose-built for reading rather than ad clickbait.
- Restraint does not mean dullness: clean Swiss/editorial grids, crisp 1px structures, intentional bold accent colors, and authentic surface materiality are encouraged.
- Use generous negative space and one obvious reading path.
- Keep information density low on covers and medium-low on inline illustrations and editorial cards.

## Explicit aesthetic exclusions

Reject generic AI-slop defaults across every preset:

- **No generic cream-and-blush prototype template look** (千篇一律的「米白 + 浅红」廉价原型套壳感).
- **No purple-blue neon spam** (烂大街紫蓝霓虹渐变、无意义发光粒子流、假全息投影).
- **No bloated drop shadows, cheap emoji clusters, fake UI buttons, or decorative English filler**.

## Three ready-to-use `style_lock` presets

Choose one preset at the start of a project or override individual tokens when the user supplies brand colors.

### 1. `magazine_editorial`（高对比现代杂志编辑风）

Best for: product commentary, design criticism, career insights, X/WeChat long-form covers, and 3:4 knowledge cards.

```yaml
style_lock:
  preset: magazine_editorial
  background: "#F7F8FA (clean cool off-white / matte fine-paper surface)"
  primary_text: "#0D0F12 (pure ink black, high-contrast grotesk or editorial serif)"
  secondary_text: "#4B5563 (neutral slate gray)"
  accent: "#FF4D00 or #0057FF (one single high-saturation editorial accent, <= 12% area)"
  grid_and_cards: "crisp typographic grid, hairline 1px #D8DEE6 dividers, sharp 4-8px radius, zero heavy drop shadows"
  imagery: "high-contrast editorial photography, architectural objects, or sculptural physical metaphors"
  lighting: "clean directional daylight with crisp contact shadows"
  texture: "subtle uncoated print paper grain"
```

### 2. `engineering_blueprint`（冷静工程蓝图风）

Best for: AI workflows, architecture breakdowns, multi-step diagrams, product mechanism explanations, and comparison matrices.

```yaml
style_lock:
  preset: engineering_blueprint
  background: "#EEF2F6 (cool light slate-blue with faint technical hairline grid)"
  primary_text: "#0F172A (deep technical ink, crisp sans + monospace labels)"
  secondary_text: "#475569 (technical annotation gray)"
  accent: "#0284C7 or #0891B2 (restrained technical blue/cyan for active paths and key nodes)"
  grid_and_cards: "1px structural lines (#CBD5E1), modular nodes, precise right-angle or smooth orthogonal connectors, crisp 6px radius"
  imagery: "clean schematic diagrams, simplified authentic UI wireframes, numbered callout pins"
  lighting: "flat even studio technical lighting, clarity over moodiness"
  texture: "subtle drafting vellum / technical grid surface"
```

### 3. `dark_instrument`（暗底精密仪器风）

Best for: Vibe Coding showcases, performance benchmarks, developer tools, system telemetry, and contrast-heavy data visuals.

```yaml
style_lock:
  preset: dark_instrument
  background: "#0B0D10 (deep graphite / carbon black, never muddy navy-purple)"
  surface_cards: "#14181F (subtle elevated panel with crisp 1px #262D38 inner border)"
  primary_text: "#F3F5F8 (crisp off-white)"
  secondary_text: "#8B95A5 (cool instrument gray)"
  accent: "#22C55E or #38BDF8 or #B7FF00 (high-visibility data/status highlight points, <= 10% area)"
  grid_and_cards: "precision instrument frames, hairline borders, crisp tabular numbers, subtle micro-status indicators"
  imagery: "dark hardware/interface macro photography, clean data plots, restrained specular highlights"
  lighting: "controlled rim light on dark brushed surfaces, zero neon bloom"
  texture: "fine anodized matte finish"
```

## Style and output are separate

Keep these tokens stable when adapting ratios:

- core visual idea
- chosen `style_lock` palette and contrast relationship
- typography character
- imagery / diagram treatment
- card border, radius, and surface discipline

Allow these tokens to adapt to the canvas:

- title line breaks
- focal placement and scale
- card orientation and count
- auxiliary label density

Do not define a platform as a visual style, and do not automatically import the acid-lime visual hammer of `yanming-cover-system` unless the user asks for cross-series continuity.

## People, products, and UI fidelity

- Use real reference images for recognizable people; preserve identity, age range, hairstyle, and natural skin texture.
- Use supplied product screenshots and logos faithfully; never invent buttons, fake metrics, or unverified UI labels.
- When no verified UI exists, use an abstract structural scaffold labeled only with concepts present in the source.

## Editorial structures

- **Concept scene**: one metaphor, one focal object, minimal labels.
- **Product scene**: one product context, one primary action, limited verified UI.
- **Comparison**: symmetric weight unless the source explicitly declares a winner.
- **Flow**: one directional path with 3–5 steps.
- **Audience / category map**: 3–5 parallel cards with aligned attributes.
- **Data visual**: one chart type, visible unit, exact source values, restrained annotation.
