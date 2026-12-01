# AI Image Generation (base images)

Claude generates base images **locally in ComfyUI** and then sets the typography itself. Operating rules (shared instance, settings per model) are in the skill [`comfyui-image-generation`](../../skills/comfyui-image-generation/SKILL.md).

## Model comparison
Same prompt, 1088 × 1360, two photo seeds and one text test ("giant 3D chrome letters spelling DIALED") per model.

![Model comparison](../../assets/model-comparison.jpg)

| Model | Settings | Time/image | Photo (skin, hands, fabric) | Text in image |
|---|---|---|---|---|
| **Qwen-Image 2.1** (int8) | 30 steps, cfg 3.5, euler/simple | ≈ 70–80 s | strong editorial look, realistic skin and eyes; but overexposed background and cool cast | "DIALED" correct, best chrome look |
| **Z-Image Turbo** | 9 steps, cfg 1, res_multistep, shift 3 | ≈ 20–30 s | most realistic, looks professionally shot | correct, but simpler |
| **Flux 3 Klein Base** (int8) | 40 steps, cfg 4 | ≈ 45–50 s | glossy, more plastic, a lot of snow noise | misspelled ("DIAIED") in this test |

Art-director feedback on the comparison:
- Flux 3 Klein's lettering was the favourite: it looks like an inflated chrome balloon. Snow in front of the person adds depth.
- Qwen 2.1 looks too cool and overexposed: realistic, but not like a professional shoot.
- Qwen 2.1 and Flux: heads tend to look too small and jackets too big.
- Z-Image looks the most realistic.

**Resulting model choice:**
- **Photos → Z-Image Turbo**, prompted with "realistic body proportions, normal head size" and "balanced exposure, sky not blown out".
- **Chrome/balloon lettering → Flux 3 Klein Base**, but **only occasionally**; type techniques should vary. Always check spelling at full resolution. In later runs all seeds were spelled correctly when the word was rendered on its own.
- **Qwen-Image 2.1 → only when text must appear exactly in the image**, and only for non-commercial work (research licence).

## Prompt formula
1. "Cinematic editorial photograph, 4:5 portrait."
2. **Place + time** (empty hall at night, athletics track at blue hour …)
3. **Person**: e.g. "seen from directly behind", plain clothing **without logos**, position ("centered, head at about 55–58 % of the image height")
4. **Upper part of the image = empty space with content** (light source, window with light shafts, sun) → room for the headline
5. **Palette with hex values** + exactly **one** accent
6. Light (rim light, backlight), "shallow depth of field, 35mm film look, fine film grain, muted contrast", mood
7. "No text, no letters, no logos, no watermark."

**Watch out:** the head position is not always respected (one runner ended up at 33 % instead of 58 %). Check after generating and adapt the layout.

### Example prompt
```
Cinematic editorial photograph, 4:5 portrait. Early sunrise at a huge empty concrete stadium stairway. A lone runner in plain dark training clothes (no logos) seen from behind and slightly below, mid-stride climbing the steep stairs, positioned centered with his head at about 58% of the image height and his body filling a large part of the lower half. Above him, at the top of the stairs, a low hazy sun as a soft glowing disc in warm dusty air — this fills the upper part of the image as calm negative space with one clear focal point. Warm palette: deep brown-black #170A03, rust #A43302, glowing amber #EB7523, soft gold #F8B64B, cream highlights #F8F5E4. Strong backlight with rim light on the runner's shoulders, long shadows down the steps, slight motion blur on the legs. Shallow depth of field, 35mm film look, fine film grain, low-contrast shadows, hopeful and determined mood. No text, no letters, no logos, no watermark.
```

## Repairing instead of regenerating
Default is **one image per motif**, reviewed strictly at full resolution. A local defect (hand, object, logo, pseudo-text) is repaired only in that area with `scripts/comfy_inpaint.py`: the crop is upscaled 2–3×, regenerated with a soft mask (Z-Image, denoise 0.7–0.9) and blended back, so the rest of the image stays pixel-identical. Only fundamental problems (pose, composition, light) lead to a new image.

## Upscaling for print
Generate drafts small (1088 × 1360) and upscale only the chosen image; that is far cheaper than generating at 2K.

| Model | Licence | Time (2×, 8 GB) | Result |
|---|---|---|---|
| **SeedVR2 3B int8** (default) | Apache 2.0 | ≈ 10 s | real detail: zipper teeth, skin pores, hair strands, seams; colours preserved (lab colour match) |
| Real-ESRGAN x4plus (fallback) | BSD-3 | a few s | sharper than Lanczos, but smooth/"plastic" |
| ~~4x-UltraSharp~~ | CC BY-NC-SA 4.0 | – | not used: non-commercial only |

Script: `scripts/upscale_queue.py seedvr2 <image…> --scale 2 --out <folder>` (only queues, like `comfy_queue.py`).
Order: **upscale → matting → composition**.
