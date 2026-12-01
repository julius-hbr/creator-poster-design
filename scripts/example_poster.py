"""Example: build a style A poster ("cinematic mantra") from any base image, then measure it.

This is a template, not the script behind a specific poster. It shows the order of decisions the
creator-poster-design skill asks for, so you can adapt it to your own images and typefaces.

    python example_poster.py base.jpg "keep moving." --font Anton-Regular.ttf --coords "N 46°33' / E 11°51'"

Needs: POSTER_FONTS pointing to a folder with the headline font and SpaceMono-Regular/Bold.ttf
(Google Fonts, OFL). Output goes to POSTER_OUT (default ./output) and never overwrites a file.
"""
import argparse, json
import numpy as np
from PIL import Image
import poster_lib as L

W, H = 1080, 1350                 # Instagram 4:5; scale up for print
HEAD_CENTER = 0.29                # headline centre at 29 % of the height (median of the references)
HEAD_WIDTH = 0.78                 # headline width relative to the poster
MIN_HEAD_CONTRAST = 3.0           # tone-on-tone is allowed for huge type, but not below 3:1 at the worst letter
MICRO_SIZE = 13                   # micro text in px at 1080 wide


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base")
    ap.add_argument("text")
    ap.add_argument("--font", default="Anton-Regular.ttf")
    ap.add_argument("--coords", default="")
    ap.add_argument("--name", default="poster.png")
    a = ap.parse_args()

    # 1. Image: crop to 4:5 around the focus point
    img = L.cover_crop(Image.open(a.base).convert("RGB"), W, H, fy=0.55)

    # 2. Headline size: fill a fixed share of the width
    size = L.fit_size(a.font, a.text, W * HEAD_WIDTH, track_rel=-0.01)
    f = L.font(a.font, size)
    cap_h = f.getbbox("H")[3] - f.getbbox("H")[1]
    y_top = int(H * HEAD_CENTER - cap_h / 2)
    mask, boxes = L.text_mask(W, H, a.text, f, W / 2, y_top, track=-0.01 * size, center=True)

    # 3. Colour from the image: same hue as the background under the type, only shifted in lightness
    under = L.mean_under(img, np.asarray(mask) > 128)
    toward = (250, 248, 240) if L.lum(under) < 0.4 else (12, 12, 14)
    plate = img.copy()            # background without type, used for measuring
    for target in np.arange(MIN_HEAD_CONTRAST, 21, 0.25):
        # raise the lightness shift until even the most critical letter reaches the minimum
        color = L.tone_to(under, target, toward)
        worst = min(L.contrast(color, L.mean_under(plate, _box_mask(b))) for b in boxes if b[2] > b[0])
        if worst >= MIN_HEAD_CONTRAST:
            break
    img = L.composite_color(img, mask, color)

    # 4. Micro text: picks light or dark automatically per position
    m = L.Micro(img, size=MICRO_SIZE)
    margin = 48
    if a.coords:
        m.text(a.coords, margin, H - margin - m.th)
    m.text(a.text.upper().rstrip("."), W - margin, H - margin - m.th, right=True)
    img = L.grain(img, sigma=5)

    # 5. Measure instead of eyeballing (the skill's quality check)
    ink = np.nonzero(np.asarray(mask) > 128)
    ink_center_x = (ink[1].min() + ink[1].max()) / 2
    report = {
        "headline_px": size,
        "size_ratio_headline_to_micro": round(cap_h / m.th, 1),
        "headline_contrast_worst_letter": round(worst, 2),
        "headline_center_height_%": round(100 * (ink[0].min() + ink[0].max()) / 2 / H, 1),
        "ink_offset_from_center_px": round(ink_center_x - W / 2, 1),
        "micro_text": m.log,
    }
    report["passed"] = bool(worst >= MIN_HEAD_CONTRAST and report["size_ratio_headline_to_micro"] >= 10
                        and abs(report["ink_offset_from_center_px"]) <= 2
                        and all(x["contrast"] >= 4.5 for x in m.log))
    path = L.save_outputs(img, a.name)
    print(path)
    print(json.dumps(report, indent=1, ensure_ascii=False))


def _box_mask(b):
    m = np.zeros((H, W), bool)
    m[max(0, b[1]):b[3], max(0, b[0]):b[2]] = True
    return m


if __name__ == "__main__":
    main()
