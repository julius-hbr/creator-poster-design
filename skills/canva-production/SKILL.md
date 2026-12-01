---
name: "canva-production"
description: "Builds poster and Instagram designs through the Canva connector: create designs, edit text and layers, brand kit, sizes, export for Instagram and print. Use for 'build in Canva', 'export from Canva', 'Canva design'."
---

# Canva Production

This skill covers the *how* in Canva. The *what* (style family, colours, typefaces, contrast) comes from `creator-poster-design`. Background: `vault/workflow/print-and-formats.md` and `vault/knowledge/image-models-licences.md` (read only when needed).

## 1. Before building
1. The concept must be fixed: format, style family, hex palette, headline typeface, micro typeface, exact text, headline position (15–55 % of the image height).
2. Load the Canva tools via tool search first (`mcp__Canva__*`). When unsure, ask the connector's `help` instead of guessing.
3. Check the brand kit (`list-brand-kits`). If one exists, use its colours and typefaces instead of inventing new ones.
4. Upload own base images (e.g. from ComfyUI) via `upload-asset-from-url` or `create-upload-url`. Only use images from the owner's own folders.

## 2. Formats
| Purpose | Size | Note |
|---|---|---|
| Instagram feed | 1080 × 1350 (4:5) | The profile grid shows 3:4: about 34 px are lost left and right, keep important content centred |
| Story / Reel | 1080 × 1920 (9:16) | Keep top ≈ 14 % (≈ 270 px), bottom ≈ 35 % (≈ 670 px) and sides ≈ 6 % free (derived from Meta's ad guidelines) |
| Poster | A format 1:√2 or 2:3 | Set up for print with bleed (≈ 3 mm) |

## 3. Building through the connector
1. **Create**: `create-design` with a suitable type when an empty design is enough. For a first draft `generate-design` (type `poster`, `instagram_post`, `your_story`) with a very precise `query`: style family, hex colours, typeface names, exact text, placement, "editorial poster style, no ad look, no buttons, no price tags, film grain". Show the candidates, then `create-design-from-candidate`.
2. **Refine** with `edit-design`: format text (colour, size, line height, tracking), position elements, add micro text, order layers (subject in front of the headline for depth).
3. **Helpers**: `remove-background` for cut-outs, `separate-image-layers` (Magic Layers) to split flat images into layers (often weak on photorealistic images, check the result), `resize-design` for further formats of a series.
4. **Series**: reuse the same template/brand template structure; autofill via brand templates is available on Pro/Teams (`create-design-from-brand-template`).
5. Show a preview and get approval before every `commit`.

## 4. Typography in Canva
- Only **one** effect per text box (shadow, lift, hollow, splice, echo, neon, background, outline, curve). For more effects, duplicate and stack the text.
- Custom fonts only as OTF/TTF/WOFF, no variable fonts.
- Functional text (headline, data, CTA) always as real Canva text, not in the AI image. Exception: deliberately rendered lettering (chrome, balloon) placed as a cut-out image.

## 5. Export
| Target | Setting |
|---|---|
| Instagram | PNG (or high-quality JPG), original size 1080 × 1350 or 1080 × 1920, sRGB |
| Print | PDF Print, 300 dpi, crop marks and bleed on, colour profile CMYK (Pro). Canva doesn't name an ICC profile: ask the print shop and request a proof |
| Large print | PNG/JPG are limited in pixel size (research: 8000 × 3125 px); A3 at 300 dpi needs 3508 × 4961 px, so use PDF Print and upscale the base image beforehand |

Process: `get-export-formats` → `export-design`. "Flatten PDF" turns text into pixels; only use it if the print shop requires it. Save exports into the project folders, never overwrite existing files; new version = new version number.

## 6. Licence pitfalls
- Never use Canva elements or fonts in logos or trademarks; fonts only inside Canva designs.
- Unedited Pro stock content online at most 480,000 pixels per file; built into an own design, the limit does not apply.
- No individual Canva elements unchanged on print-on-demand products.
- AI training on user content is on by default for Free/Pro (opt-out in the settings). Point this out when client material is involved.

## 7. Known connector issues
- Aborted or hanging edits: check the state with `read-design`, then retry selectively, don't blindly create a new design.
- Error 402 = quota exhausted, 429 `model_capacity_reached` for image generation: try again later and tell the user.
