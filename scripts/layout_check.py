"""Measure the layout of finished posters: where the visual activity sits, how large the calm
zone is and where the centre of gravity lies. Use it to compare variants with numbers.

    python layout_check.py poster1.png poster2.png ... [--json report.json]
"""
import argparse, json, os
import numpy as np
from PIL import Image
from scipy import ndimage


def measure(path):
    a = np.asarray(Image.open(path).convert("RGB"), float) / 255
    H = a.shape[0]
    g = ndimage.gaussian_gradient_magnitude(a.mean(2), 2.0)
    # activity per row (ignoring grain): share of pixels with a clear edge
    act = ndimage.uniform_filter1d((g > 0.02).mean(1), max(1, int(0.03 * H)))
    thirds = [round(float(act[int(i * H / 3):int((i + 1) * H / 3)].mean()), 3) for i in range(3)]
    # longest calm zone (activity below 25 % of the median), in % of the height
    lab, n = ndimage.label(act < 0.25 * np.median(act))
    longest = max([(lab == k).sum() for k in range(1, n + 1)] or [0]) / H
    # centre of gravity of the activity (0 = top, 1 = bottom)
    cog = float((act * np.arange(H)).sum() / max(act.sum(), 1e-9) / H)
    return {"poster": os.path.basename(path), "activity_top_mid_bottom": thirds,
            "calmest_zone_%": round(100 * longest, 1), "centre_of_gravity": round(cog, 2)}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("images", nargs="+")
    ap.add_argument("--json")
    a = ap.parse_args()
    rows = [measure(p) for p in a.images]
    for r in rows:
        print(f"{r['poster']:<28} top/mid/bottom {r['activity_top_mid_bottom']}  calm {r['calmest_zone_%']:>5} %  "
              f"centre {r['centre_of_gravity']}")
    if a.json:
        json.dump(rows, open(a.json, "w"), indent=1)
