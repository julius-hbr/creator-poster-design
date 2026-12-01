# Cutting Out and Embedding (print-ready)

Learned the hard way: figures looked like they were floating, had a light halo, and the first fix (a blurred edge) was clearly visible at print size. The final approach is implemented as reusable functions (`matte`, `place_matted`, `place_grounded`, `dir_light`).

## Principle
**Never blur edges and never fill them with smeared colours.** A cut-out needs three things: an exact alpha mask, clean edge colours (without the studio fringe) and a connection to the new background (shadow, light).

## 1. Mask
- **rembg `isnet-general-use`** instead of `u2net_human_seg`. u2net was 5–8 px too large around shoes and trouser hems, leaving bright studio floor as a fringe.
- Use the mask only as a **trimap**: definitely person = mask eroded by ~4 px, definitely background = dilated by ~4 px, in between "unknown".

## 2. Matting + decontamination (the actual fix)
- **Closed-form matting** in the unknown band: `pymatting.estimate_alpha_cf(image, trimap)`. It calculates per pixel how much person and how much background it contains. Hair stays as individual strands.
- **Estimate the edge colours**: `pymatting.estimate_foreground_ml(image, alpha)`. Removes the colour fringe from the studio background while keeping texture (fabric, hair).
- Then composite **without erosion and without blur**: `out = F·α + background·(1−α)`.
- **Run matting at render resolution** (for print: on the upscaled photo), don't enlarge the mask afterwards. Cache the result.

## 3. Grounded, not floating
- **Take the real ground shadow from the studio photo**: compare the floor brightness next to the feet against a clean floor reference → shadow map, placed into the poster at the same scale as the figure. Close the gap directly at the silhouette with dilation, otherwise a bright ring appears.
- **Contact shadow** directly under the soles: narrow, dark, little blur.
- Never an invented shadow ellipse as the only shadow.

## 4. Match the light
- **No rim light all around**: rim light without a direction looks like an outline, especially on legs and at the bottom.
- Directional light only on edges whose normal points towards the light source, fading softly inwards, weaker on dark fabric.
- Don't lay a coloured second light flat over the figure; weight it by brightness.
- Convert a colour cast from the studio photo (e.g. blue edge light) into warm grey before placing.

## 5. Check
- **At 100–200 % in the print file**: hair, shoulders, shoes, hems. Not just on a phone or in a contact sheet.
- Save before/after crops as a comparison board.

## Even better (when it fits)
- **Generate the photo directly with the poster background and light direction** and only put the type *behind* the person via a mask. Then the person never has to be placed onto a new background.
- Print sharpness: **upscale first (SeedVR2), then matte.**
