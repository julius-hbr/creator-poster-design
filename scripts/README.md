# Scripts

A small, reusable toolkit behind the skills. These are **not** the scripts of individual posters: they are the building blocks and one example, so you can make your own designs with your own images, words and typefaces.

| File | Purpose |
|---|---|
| `poster_lib.py` | Building blocks: WCAG contrast, type colour taken from the image, cropping, text masks with letter boxes, micro text with automatic light/dark choice, barcode, crosshairs, halftone, crumpled paper, spray edges, grain, saving that never overwrites |
| `example_poster.py` | Template for a style A poster from any base image: crop, fit the headline, pull the colour from the image, add micro text, then **measure** the result (contrast at the worst letter, size ratio, position, centring) |
| `layout_check.py` | Compares finished posters by numbers: activity per third, calmest zone, visual centre of gravity |
| `comfy_queue.py` | Queues image jobs in a local ComfyUI (Z-Image Turbo, Qwen-Image, Flux Klein) and collects the results; only adds jobs, never clears the queue |
| `comfy_inpaint.py` | Local repair of AI images (hands, objects): regenerates only a soft-masked crop and blends it back, the rest stays pixel-identical |
| `upscale_queue.py` | Print upscaling with SeedVR2 3B or Real-ESRGAN |

## Quick start
```bash
pip install -r requirements.txt
export POSTER_FONTS=./fonts      # Anton-Regular.ttf, SpaceMono-Regular.ttf, SpaceMono-Bold.ttf (Google Fonts, OFL)
export POSTER_OUT=./output
python example_poster.py my_photo.jpg "keep moving." --coords "N 46°33' / E 11°51'"
python layout_check.py output/3_Instagram-4x5/*.png
```
For image generation, run a local [ComfyUI](https://github.com/comfyanonymous/ComfyUI) on port 8188 and set `COMFYUI_OUTPUT` to its output folder.
