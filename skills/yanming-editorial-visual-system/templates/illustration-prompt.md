# Inline Illustration and Editorial Infographic Prompt Template

Use this template for `inline_illustration` and `editorial_infographic` (including `portrait_3_4` knowledge cards). Replace every bracketed field and remove unused modules.

## Output Spec

```yaml
asset_type: [inline_illustration|editorial_infographic]
platform: [platform or none]
aspect_ratio: "[ratio]"
target_size: "[width]x[height]"
layout_family: [panoramic|landscape|square|portrait]
safe_area:
  top: "[percent]"
  bottom: "[percent]"
  left: "[percent]"
  right: "[percent]"
information_density: medium_low
text_rendering_strategy: [minimal-generated-text|editable-overlay]
style_lock_preset: [magazine_editorial|engineering_blueprint|dark_instrument|custom]
```

## Generation Prompt

Create a clear editorial **[concept illustration|product scene|comparison visual|process diagram|audience map|data visual|3:4 knowledge card]** at an exact **[aspect ratio]** and target size **[pixel size]**. Design it natively as a **[layout family]** composition.

Explain this single idea: **[concept or relationship]**. The viewer should grasp **[intended takeaway]** without reading a wall of text.

Primary content: **[subject or central object]**.

Structure: **[one relationship only: comparison, 3–5 step flow, 3–4 vertical cards, hierarchy, cause/effect, or single concept scene]**. Arrange the elements as **[responsive structure]** and preserve one clear reading path. Keep all labels and essential objects inside **[safe area]**.

Use only source-supported facts:

- Product names: **[names or none]**
- Verified labels: **[labels or none]**
- Verified values and units: **[values or none]**
- Reference UI, logos, or people: **[references or none]**

Do not add facts, features, quotes, values, buttons, logos, or conclusions absent from the source.

Text: use **[number]** short labels at most. Preserve these strings exactly: **[exact strings]**. [If editable-overlay: render clean, unobstructed label-safe boxes and add final Chinese typography as an editable layer afterward.]

Art direction: **[style_lock preset tokens or custom brand lock]**. Use crisp contrast, **[palette]**, **[lighting]**, **[illustration/photography/UI treatment]**, **[card and 1px divider system]**, and generous negative space. Make parallel items visually parallel. Use the single accent color strictly to clarify hierarchy or direction.

The final frame must be recomposed natively for **[aspect ratio]**. Do not crop, stretch, letterbox, or pad another layout.

## Optional module: comparison

Give each option equal visual weight unless the source explicitly recommends one. Keep aligned attributes and parallel labels across options.

## Optional module: flow

Use one clear direction and 3–5 steps. Make start, progression, and outcome unambiguous. Do not branch unless the source contains a real decision point.

## Optional module: data

Use one chart type. Show exact unit and source-verified values. Avoid decorative axes or shapes that imply unsupported precision.

## Exclusions

No cream-and-blush generic prototype template look, no purple-blue neon gradients, no fake data, no fake UI, no fake logo, no random English filler, no dense paragraphs, no heavy drop shadows, no emoji/icon clutter, no ambiguous arrows, no clipped labels, no key element outside the safe area, no ratio approximation, no adaptation by cropping.
