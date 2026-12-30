# Cover QA Rubric

## Hard failures

Reject and regenerate the cover immediately when any condition is true:

- Ratio is not mathematically exact 3:4 (`validate_cover.py` returns `exact_3_by_4: false`).
- Output is smaller than 1080 × 1440 px without explicit user approval.
- Any confirmed title character is missing, duplicated, substituted, or invented.
- **In default Acid Lime mode (`#B7FF00`)**: the main accent shifts into mustard, gold, beige, orange-yellow, or an overall warm cast. (When the user explicitly overrode the brand accent color, verify fidelity to the user's chosen hex instead.)
- When a real person is requested: the face is not recognizable from reference image 1.
- Hands, fingers, eyes, teeth, or hero objects contain obvious generation defects.
- Title, face, hand, or key proof element is clipped or outside the dynamic safe area (`6.7%` sides, `6.7%` top, `12.5%` bottom).
- The visual introduces unrelated brands, logos, watermarks, or third-party creator identities.
- The main title cannot be read within one second at 270 × 360 px.

## Scored review

Score out of 100:

| Criterion | Points |
|---|---:|
| One-second title readability | 25 |
| Title, subject, and hero-object / proof hierarchy | 20 |
| Clean color balance and neutral skin (or clean material tone in no-person mode) | 15 |
| Topic relevance and visual metaphor | 15 |
| Identity / product fidelity, anatomy, and material realism | 10 |
| Distinctive system consistency | 10 |
| Safe area and exact 3:4 delivery (`validate_cover.py`) | 5 |

Require at least 80 points and zero hard failures.

## Thumbnail inspection

At 270 × 360 px, verify:

- The first reading is the main hook, not a logo or decoration.
- The primary subject (face + hero object, or giant product / before-after split) remains immediately recognizable.
- Accent and white lettering stay clearly separated from the background.
- The title retains crisp line breaks and does not collapse into a dense block.
- Supporting copy stays secondary and never reads as visual noise.

## Nine-grid inspection

When reviewing a series, verify:

- The signature accent appears consistently without occupying the exact same patch on every cover.
- Alternate bright studio, cobalt cinematic, contextual scenes, and occasional no-person proof covers to avoid a monotonous template wall.
- Maintain consistent title energy, shadow discipline, portrait/material realism, and safe margins.
- Do not repeat one gesture, room, prop, or layout for more than two consecutive covers.
