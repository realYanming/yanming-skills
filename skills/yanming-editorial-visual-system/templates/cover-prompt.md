# Article Cover Prompt Template

Use this template for `article_cover`. Replace every bracketed field and remove unused optional lines.

## Output Spec

```yaml
asset_type: article_cover
platform: [platform or none]
aspect_ratio: "[ratio]"
target_size: "[width]x[height]"
layout_family: [panoramic|landscape|square|portrait]
safe_area:
  top: "[percent]"
  bottom: "[percent]"
  left: "[percent]"
  right: "[percent]"
information_density: low
text_rendering_strategy: [one-shot|editable-overlay]
style_lock_preset: [magazine_editorial|engineering_blueprint|dark_instrument|custom]
```

## Generation Prompt

Create a publication-ready editorial article cover at an exact **[aspect ratio]** and target size **[pixel size]**. Build a native **[layout family]** composition for **[publishing context]**. This is a reading-oriented editorial visual, not a feed-first clickbait thumbnail.

The cover must communicate one idea: **[core claim]**.

Use **[primary visual subject]** as the focal point. Show **[specific scene, action, product context, or metaphor]**. Preserve **[reference person/product/logo/UI constraints]** faithfully where reference material is supplied. Do not invent product features, interface text, statistics, logos, or proof.

Composition: **[responsive structure from the selected layout family]**. Keep the title and all critical subjects inside **[safe area]**. Reserve deliberate negative space for the title. Maintain one clear reading order: title → focal visual → optional supporting cue. Use at most **[number]** supporting elements.

Title: **“[exact confirmed title]”**. Preserve every character. Set it in **[line count]** lines at most. [If editable-overlay: Do not render final title text; leave a clean, high-contrast title-safe region for later editable typography.] Optional supporting line: **“[supporting line]”**.

Art direction: **[style_lock preset tokens or custom brand lock]**. Maintain crisp contrast, clean grid discipline, generous negative space, **[palette]**, **[lighting]**, **[image treatment]**, and **[card/border/texture behavior]**.

The final frame must be designed natively for **[aspect ratio]**. Do not crop, stretch, letterbox, or pad another composition.

## Exclusions

No feed-style clickbait framing, no oversized personal-IP face unless required by the source, no cream-and-blush generic prototype template look, no purple-blue neon spam, no heavy drop shadows, no random English filler, no fake UI, no fake logos, no invented metrics, no icon wall, no dense footer bar, no illegible Chinese text, no clipped title, no key element outside the safe area, no ratio approximation, no adaptation by cropping.
