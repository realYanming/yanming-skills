# Visual System

## Contents

1. Canvas and safe area
2. Color system (default signature preset and explicit override)
3. Typography and Chinese rendering policy
4. Person, hero object, and no-person variants
5. Background and lighting
6. Information density
7. Exclusions

## Canvas and safe area

- Canvas: exact 3:4 portrait.
- Standard output: 1080 × 1440 px (or a larger exact 3:4 multiple).
- Dynamic safe-area ratios (computed automatically by `scripts/validate_cover.py`):
  - Left and right margins: 6.7% (72 px at 1080 × 1440).
  - Top margin: 6.7% (96 px at 1080 × 1440).
  - Bottom protected area: 12.5% (180 px at 1080 × 1440).
- Title zone: normally the upper 28–38% of the frame, adjusted around face or hero object.
- Face zone (when a person is present): keep both eyes and full mouth inside the safe frame with comfortable margin.
- Thumbnail test: inspect at 270 × 360 px.

Use `assets/safe-area.svg` as the reference overlay for 1080 × 1440 px.

## Color system

### Default signature preset (Acid Lime)

Use this preset unless the user explicitly specifies another brand accent color:

| Role | Color | Usage |
|---|---|---|
| Signature accent (default) | `#B7FF00` | Keywords, brush strokes, arrows, one hero highlight |
| Clean white | `#F8FAF7` | Supporting title line and high-contrast copy |
| Ink black | `#0B1014` | Shadow, outline, dark background |
| Deep navy | `#071B35` | Cool shadow, cinematic background |
| Cobalt blue | `#075FCB` | Optional cool environment |
| Soft sand | `#F2D2AE` | Optional warm environment, never as title color |

Target area distribution:

- Environment and background: 55–65%.
- Subject (person + hero object, or product/proof centerpiece): 25–35%.
- Signature accent: 12–18%.
- White: 8–15%.
- Any extra alert color: no more than 5%.

In default Acid Lime mode, keep `#B7FF00` cool, green-dominant, crisp, and high saturation. Use it on no more than two hierarchy levels, and never let it tint skin, walls, or the whole frame.

### Explicit brand-accent override

When the user specifies a custom brand accent color (for example, electric cyan `#00E5FF`, signal orange `#FF5500`, or vermilion `#FF3B30`):

- Replace `#B7FF00` with the requested accent across keyword typography and directional strokes while keeping the same 12–18% area cap and contrast ratio against the background.
- Keep Clean White `#F8FAF7` and Ink Black `#0B1014` / Deep Navy `#071B35` as structural contrast anchors unless the user also overrides them.
- Record `accent_mode: custom (<HEX>)` in the prompt and QA review; the mustard/gold drift hard fail applies only to `accent_mode: default_acid_lime`.

## Typography and Chinese rendering policy

- Main title: 4–12 Chinese characters, maximum two primary lines.
- Use heavy brush, marker, or compressed display lettering with visible stroke energy.
- Apply an 8–12° forward slant when it strengthens momentum.
- Mix the accent color and white by phrase; do not alternate every character.
- Scale the strongest keyword to 1.3–1.6 times the supporting phrase.
- Prefer a deep-navy or ink-black offset shadow with firm edges rather than a puffy cartoon sticker outline.
- Add at most one small proof line, badge, or English product name.

Rendering path:

- **Short titles (≤ 8 Chinese characters)**: Direct one-shot generation is allowed with modern high-accuracy models, followed by strict character-by-character verification.
- **Multi-line / > 8 characters / rare glyphs / any error on first try**: Immediately switch to the two-stage path (generate a clean text-safe base with a deliberately quiet upper title region, then place an editable text layer).

## Person, hero object, and no-person variants

### With a real person

- Person coverage: 35–50% of the canvas.
- Use a 24–28 mm wide-angle photographic feel for energetic topics.
- Keep the face recognizable from reference image 1 with natural skin texture.
- Use direct eye contact unless the story requires looking at the hero object.
- Enlarge one hand, device, product, or object toward the lens to 1.5–2.5 times its expected visual scale.
- Foreground overlap may cover part of the torso, never the eyes or mouth.
- Use a subtle white or scene-consistent rim light instead of a thick cutout stroke.

### Without a real person

- Use a single dominant centerpiece taking 35–55% of the canvas: either a sculpted giant product/UI closeup (`product-hero-no-person`) or a stark before/after proof frame (`proof-compare-no-person`).
- Preserve authentic UI, device materials, physical depth, and directional lighting so the cover keeps commercial punch instead of turning into a flat slide.
- Keep the exact same bold brush title hierarchy and 1-second thumbnail readability.

## Background and lighting

Choose one mood:

- **Bright creator studio**: Neutral daylight, clean office, studio, or desk workspace; controlled warmth without yellow cast.
- **Cobalt cinematic**: Deep navy, cobalt, graphite, stage, lab, or city night; directional key light and cool ambient fill.
- **Contextual real scene**: Topic-specific physical environment with believable depth; simplify secondary details behind the title.

## Information density

Priority order:

1. Main hook title.
2. Primary subject (face + hero object, or giant product / before-after proof).
3. Supporting phrase or single metric.
4. Up to three supporting logos, cards, or labels.
5. At most one directional stroke or arrow.

## Exclusions

- In default Acid Lime mode: creamy yellow, mustard, gold, orange-yellow, sepia, or an overall warm cast.
- Thin typography, low-contrast gray text, quiet editorial minimalism, or dead empty blocks.
- Generic holograms, purple-blue neon spam, random data streams, or unrelated sci-fi overlays.
- More than five floating objects, logo walls, or emoji clusters.
- Unreadable pseudo-Chinese, altered confirmed titles, plastic skin, distorted hands, or face blocked by text.
