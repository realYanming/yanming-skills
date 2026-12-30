# Editorial Visual QA Checklist

Run this checklist before delivery. Any item marked **Hard fail** requires revision or regeneration.

## Routing and intent

- [ ] The visual supports long-form reading, structural explanation, or 3:4 editorial knowledge cards.
- [ ] A feed-first personal-IP high-click 3:4 cover was not mistakenly kept here instead of `yanming-cover-system`.
- [ ] Scope did not drift into rewriting the article, fabricating research, or building a full slide deck.

## Automated validation (`validate_visual.py`)

- [ ] **Hard fail:** `python3 scripts/validate_visual.py PATH_TO_IMAGE --preset <preset>` (or `--ratio <w:h>`) returns `"pass": true`.
- [ ] **Hard fail:** Actual dimensions and ratio match the declared `output_spec` within tolerance.
- [ ] Detected `layout_family` matches the ratio thresholds in `references/output-presets.yaml`.
- [ ] An explicit user-requested ratio was never overwritten by a platform default.
- [ ] Title, face, logo, UI evidence, and key labels sit inside the reported `safe_area_px`.

## Responsive composition

- [ ] **Hard fail:** Ratio changes were recomposed independently rather than cropped, padded, or stretched from another ratio.
- [ ] Core thesis, title wording, subject, and `style_lock` stay consistent across variants.
- [ ] Line breaks, card stack direction, and density match the layout family (`portrait` keeps 3–4 cards max).
- [ ] There is one clear reading path.

## Content fidelity

- [ ] **Hard fail:** Confirmed Chinese title and labels match character by character.
- [ ] **Hard fail:** Zero invented numbers, product claims, quotes, logos, UI controls, or conclusions.
- [ ] Product names, comparison weights, units, and data values match the source text.
- [ ] Any referenced person or product remains faithful to the supplied reference images.

## Editorial quality and anti-slop check

- [ ] Covers communicate one main claim within two seconds; inline visuals explain one concept cleanly.
- [ ] Text remains legible at real in-article or mobile card display width.
- [ ] Chosen `style_lock` preset (`magazine_editorial`, `engineering_blueprint`, `dark_instrument`, or custom brand lock) is applied consistently.
- [ ] Zero generic cream-and-blush prototype template look, zero purple-blue neon spam, zero random English filler, and zero emoji/icon clutter.

## Text rendering

- [ ] Generated Chinese text has clean strokes with no missing, duplicated, or mangled glyphs.
- [ ] Complex multi-line text or any failed one-shot render was switched to a text-safe base plus editable typography layer.

## Delivery note

State the final pixel dimensions, actual ratio, resolved preset, `layout_family`, and confirm whether `validate_visual.py` passed.
