# Prompt Recipes

## Accent configuration

Before assembling the prompt, set the accent variables:

- **Default preset (`accent_mode: default_acid_lime`)**: `[ACCENT_NAME] = acid lime`, `[ACCENT_HEX] = #B7FF00`. Include the anti-mustard/gold exclusion.
- **Explicit user override (`accent_mode: custom`)**: set `[ACCENT_NAME]` and `[ACCENT_HEX]` to the user's specified brand color, and omit the acid-lime-specific anti-warm restriction while keeping clean contrast and natural skin tones.

## Base prompt contract (with real person)

Write the final prompt in this order:

1. Canvas and genre.
2. Reference identity.
3. Foreground hero object.
4. Person placement, expression, gesture, and gaze.
5. Exact title and hierarchy.
6. Supporting material.
7. Background and lighting.
8. Palette and material finish.
9. Safe-area and readability constraints.

```text
Create an exact 3:4 portrait social cover, target 1080 × 1440 px, high-impact commercial creator photography with believable depth.

Use reference image 1 to preserve the same person's recognizable identity, facial structure, age range, hairstyle, and natural skin texture. Place the person [POSITION], covering about [PERCENT] of the canvas, with [EXPRESSION], [GESTURE], and [GAZE]. Use a subtle white or scene-consistent rim light.

In the foreground, place [HERO OBJECT] [SPATIAL RELATIONSHIP]. Use a 24–28 mm wide-angle perspective so the foreground object feels 1.5–2.5 times larger while the face remains natural.

Place the exact Chinese title "[TITLE]" in the upper [ZONE]. Keep every character unchanged. Use heavy energetic brush-display lettering with an 8–12° forward slant, [ACCENT_NAME] [ACCENT_HEX] for [KEY PHRASE], clean white #F8FAF7 for [SUPPORTING PHRASE], and a crisp deep-navy #071B35 or ink-black #0B1014 offset shadow. Maximum two primary lines.

[SUPPORTING MATERIAL INSTRUCTIONS]

Build a [MOOD] background tied directly to [TOPIC], with [LIGHTING], neutral skin tones, controlled depth of field, and simplified secondary details. [ACCENT_NAME] occupies only 12–18% of the image and does not tint the skin or entire environment.

Keep all title text, eyes, mouth, hands, and proof elements inside 6.7% side margins (72 px at 1080×1440), 6.7% top margin (96 px), and 12.5% bottom protected area (180 px). The title must remain readable at 270 × 360 px. Exact 3:4 ratio with no padding, stretching, frame, or border.
```

## Base prompt contract (no-person variants)

Use this contract for `product-hero-no-person` and `proof-compare-no-person`:

```text
Create an exact 3:4 portrait social cover, target 1080 × 1440 px, high-impact commercial product and editorial showcase photography with dramatic spatial depth and zero human subjects.

In the middle-to-lower canvas (covering 40–55%), place [HERO PRODUCT / UI CLOSEUP OR BEFORE-AFTER PROOF PANELS] using reference images [REFS] faithfully without altering supplied logos or real interface structure. Angle the centerpiece with a 24–28 mm wide-angle perspective, tactile real-world materials, crisp reflections, and directional rim light.

Place the exact Chinese title "[TITLE]" in the upper 26–35%. Keep every character unchanged. Use heavy energetic brush-display lettering with an 8–12° forward slant, [ACCENT_NAME] [ACCENT_HEX] for [KEY PHRASE], clean white #F8FAF7 for [SUPPORTING PHRASE], and a crisp deep-navy #071B35 or ink-black #0B1014 offset shadow. Maximum two primary lines.

Build a [MOOD] studio or dark-graphite / deep-navy background with clean depth separation so the foreground centerpiece and title pop at 270 × 360 px thumbnail size. Keep [ACCENT_NAME] [ACCENT_HEX] to 12–18% of the frame.

Keep all title text, product focal details, numbers, and proof panels inside 6.7% side margins, 6.7% top margin, and 12.5% bottom protected area. Exact 3:4 ratio with no padding, stretching, frame, or border.
```

## Layout modules

Append only the selected module.

### `forced-perspective-hero`
```text
Make the product, device, logo object, or hand the closest foreground layer. Let it overlap the torso slightly while keeping the full face unobstructed. The title occupies the upper 28–35%, the person sits in the middle-lower field, and the hero object creates the main depth cue.
```

### `title-and-person-hammer`
```text
Make one title keyword the visual hammer at 1.3–1.6 times the supporting phrase. Keep the person centered or slightly offset in the lower half, using a direct gesture that points toward or frames the keyword. Use only one small supporting symbol or proof label.
```

### `tool-orbit`
```text
Arrange three to five supplied tool icons or cards in a shallow arc around the person's hands and shoulders. Preserve each supplied logo accurately, vary scale and depth, and keep the orbit secondary to the face and title.
```

### `cinematic-scene`
```text
Integrate the person into one topic-specific physical environment with a clear visual metaphor. Use full-body or three-quarter framing, directional light, real materials, and one memorable environmental action. Avoid generic futuristic effects.
```

### `proof-led-result`
```text
Make one supplied screenshot, number, result card, or before/after comparison the main evidence layer. Connect the person's gaze or gesture to it. Keep all other cards and decorations subordinate.
```

### `product-hero-no-person`
```text
Make one oversized product, device, or real UI window the unmistakable visual hero angled toward the lens. Keep supporting badges to at most two and ensure the centerpiece silhouettes cleanly at thumbnail size.
```

### `proof-compare-no-person`
```text
Split the evidence zone into a bold Before vs After comparison separated by one sharp diagonal or vertical accent divider. Keep the Before side visibly muted or cluttered and the After side crisp, bright, and immediately readable without zooming in.
```

## Exclusion block

Keep the exclusion block concise (remove the mustard/gold line only when the user explicitly overrides the accent to a warm brand hue):

```text
Exclude creamy yellow, mustard, gold, sepia grading, muddy beige, purple-blue neon spam, thin typography, unreadable pseudo-Chinese, altered title characters, excessive stickers, random emojis, generic holograms, particle streams, plastic skin, distorted hands, duplicated fingers, face obstruction, cropped title, and any ratio other than exact 3:4.
```

## Two-stage text-safe prompt

Use when the title exceeds 8 Chinese characters with complex breaks, contains rare glyphs, or fails character verification on one-shot rendering:

```text
Create the same exact 3:4 composition without any letters, words, numbers, logos, watermarks, or pseudo-text. Preserve a deliberately darker and visually quiet title-safe region in the upper 28–35% for later editable typography. Do not place important facial features or hero objects inside that title-safe region.
```

Then add the confirmed title as an editable layer using `references/visual-system.md`.
