"""Reusable building blocks for editorial posters: colour and WCAG contrast, masks, cropping,
typography, micro text, textures and safe saving.

Configure with environment variables:
  POSTER_OUT    output folder (default: ./output)
  POSTER_FONTS  folder with .ttf files (default: ./fonts)
"""
import os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage

PROJ = os.environ.get("POSTER_OUT", "output")
FONTS = os.environ.get("POSTER_FONTS", "fonts")


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), int(size))


# ---------- Colour ----------
def lum(c):
    c = [x / 255 for x in c[:3]]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def hexc(c):
    return "#%02X%02X%02X" % tuple(int(round(x)) for x in c[:3])


def hx(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def tone_to(bg, target, toward):
    """Shift colour bg towards `toward` until the contrast reaches `target` (same hue, different lightness)."""
    bg, toward = np.array(bg, float), np.array(toward, float)
    for t in np.linspace(0, 1, 300):
        c = bg + (toward - bg) * t
        if contrast(c, bg) >= target:
            return tuple(c)
    return tuple(toward)


def mean_under(img, mask_bool):
    a = np.asarray(img.convert("RGB"), float)
    return tuple(a[mask_bool].mean(0)) if mask_bool.any() else (128, 128, 128)


# ---------- Masks ----------
def person_mask(base, cache_path):
    if os.path.exists(cache_path):
        return Image.open(cache_path).convert("L")
    from rembg import remove, new_session
    m = remove(base.convert("RGB"), session=new_session("u2net_human_seg"), only_mask=True)
    m.save(cache_path)
    return m


def prep_mask(alpha, W, H, erode_px=2):
    m = np.asarray(alpha.resize((W, H), Image.LANCZOS), float) / 255.0 > 0.5
    m = ndimage.binary_erosion(m, iterations=max(1, int(erode_px)))
    soft = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8 * W / 1080))
    return m, soft


def cover_crop(img, W, H, fx=0.5, fy=0.5, zoom=1.0):
    """Crop to W:H around the focus point fx/fy, optionally zoomed in."""
    r = W / H
    w, h = img.size
    if w / h > r:
        cw, ch = h * r, h
    else:
        cw, ch = w, w / r
    cw, ch = cw / zoom, ch / zoom
    x0 = min(max(0, fx * w - cw / 2), w - cw)
    y0 = min(max(0, fy * h - ch / 2), h - ch)
    return img.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS)


# ---------- Text ----------
def text_width(f, s, track):
    return sum(f.getlength(ch) for ch in s) + track * (len(s) - 1)


def text_mask(W, H, s, f, x, y_cap_top, track=0.0, center=False, right=False):
    """Render text as an L mask; y is the top of the cap height. Returns the mask and one box per letter."""
    layer = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(layer)
    tw = text_width(f, s, track)
    if center:
        x -= tw / 2
    if right:
        x -= tw
    cap = f.getbbox("H")
    y0 = y_cap_top - cap[1]
    boxes = []
    for ch in s:
        d.text((x, y0), ch, font=f, fill=255)
        bb = f.getbbox(ch)
        boxes.append((int(x + bb[0]), int(y0 + bb[1]), int(x + bb[2]), int(y0 + bb[3])))
        x += f.getlength(ch) + track
    return layer, boxes


def fit_size(fontname, s, target_w, track_rel=0.0, start=300):
    size = start
    for _ in range(25):
        f = font(fontname, size)
        w = text_width(f, s, track_rel * size)
        size = max(8, size * target_w / w)
    return int(size)


def composite_color(img, mask_L, color, opacity=1.0):
    a = np.asarray(img.convert("RGB"), float)
    m = (np.asarray(mask_L, float) / 255.0 * opacity)[..., None]
    out = a * (1 - m) + np.array(color[:3], float) * m
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def composite_rgba(img, rgba):
    base = img.convert("RGBA")
    base.alpha_composite(rgba)
    return base.convert("RGB")


# ---------- Micro typography ----------
class Micro:
    LIGHT, DARK = hx("#EEF4F5"), hx("#0C324A")

    def __init__(self, img, size=15, light=None, dark=None):
        self.img = img
        self.d = ImageDraw.Draw(img)
        self.s = img.width / 1080
        self.size = int(round(size * self.s))
        self.f = font("SpaceMono-Regular.ttf", self.size)
        self.fb = font("SpaceMono-Bold.ttf", self.size)
        cap = self.f.getbbox("H")
        self.cap_top, self.th = cap[1], cap[3] - cap[1]
        self.log = []
        if light: self.LIGHT = light
        if dark: self.DARK = dark

    def pick(self, box):
        a = np.asarray(self.img.crop(tuple(int(v) for v in box)).convert("RGB"), float).reshape(-1, 3)
        bg = tuple(a.mean(0))
        # pick light or dark text, whichever has more contrast to the background
        kl, kd = contrast(self.LIGHT, bg), contrast(self.DARK, bg)
        return (self.LIGHT, kl, bg) if kl >= kd else (self.DARK, kd, bg)

    def text(self, s, x, y_top, track=0.25, bold=False, right=False, center=False, color=None):
        f = self.fb if bold else self.f
        tr = track * self.size
        tw = text_width(f, s, tr)
        x0 = x - tw if right else (x - tw / 2 if center else x)
        box = (x0 - 3 * self.s, y_top - 3 * self.s, x0 + tw + 3 * self.s, y_top + self.th + 3 * self.s)
        c, k, bg = self.pick(box)
        if color is not None:
            c, k = color, contrast(color, bg)
        xx = x0
        for ch in s:
            self.d.text((xx, y_top - self.cap_top), ch, font=f, fill=tuple(int(v) for v in c))
            xx += f.getlength(ch) + tr
        self.log.append({"text": s, "color": hexc(c), "bg": hexc(bg), "contrast": round(k, 2)})
        return tw

    def barcode(self, x_right, y_bottom, w=118, h=26, label="FW/26", seed=26):
        s = self.s
        rng = random.Random(seed)
        w, h = int(w * s), int(h * s)
        x1 = x_right - w
        box = (x1, y_bottom - h - self.th * 2, x_right, y_bottom)
        c, k, bg = self.pick(box)
        x = 0
        top = y_bottom - self.th - int(self.th * 0.9) - h
        while x < w:
            bw = rng.choice([1, 1, 2, 3]) * s
            if x + bw <= w:
                self.d.rectangle([x1 + x, top, x1 + x + bw - 1, top + h], fill=tuple(int(v) for v in c))
            x += bw + rng.choice([1, 2, 2, 3]) * s
        if label:
            self.text(label, x_right, y_bottom - self.th, right=True, color=c)
        self.log.append({"text": "barcode", "color": hexc(c), "bg": hexc(bg), "contrast": round(k, 2)})

    def crosshair(self, cx, cy, r=14, color=None):
        s = self.s
        r = r * s
        c, k, bg = self.pick((cx - r, cy - r, cx + r, cy + r))
        c = color or c
        lw = max(1, int(round(1.2 * s)))
        col = tuple(int(v) for v in c)
        self.d.line([(cx - r, cy), (cx + r, cy)], fill=col, width=lw)
        self.d.line([(cx, cy - r), (cx, cy + r)], fill=col, width=lw)
        self.d.ellipse([cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45], outline=col, width=lw)

    def brackets(self, box, length=18, color=None):
        s = self.s
        x1, y1, x2, y2 = box
        L = length * s
        c, k, bg = self.pick(box)
        col = tuple(int(v) for v in (color or c))
        lw = max(1, int(round(1.2 * s)))
        for (x, y, dx, dy) in [(x1, y1, 1, 1), (x2, y1, -1, 1), (x1, y2, 1, -1), (x2, y2, -1, -1)]:
            self.d.line([(x, y), (x + dx * L, y)], fill=col, width=lw)
            self.d.line([(x, y), (x, y + dy * L)], fill=col, width=lw)


# ---------- Textures ----------
def grain(img, sigma=7.0, seed=7):
    W, H = img.size
    g = np.random.default_rng(seed).normal(0, sigma, (H, W, 1))
    g = ndimage.gaussian_filter(g, (0.6 * W / 1080, 0.6 * W / 1080, 0))
    return Image.fromarray(np.clip(np.asarray(img, float) + g, 0, 255).astype(np.uint8))


def paper_texture(W, H, seed=3, folds=14):
    """Crumpled paper: random folds with light/shadow plus fine fibre. Returns a multiplicative float map (~1.0)."""
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    t = np.zeros((H, W))
    for _ in range(folds):
        ang = rng.uniform(0, np.pi)
        nx, ny = np.cos(ang), np.sin(ang)
        c = rng.uniform(-0.2, 1.2) * (W * abs(nx) + H * abs(ny))
        dist = xx * nx + yy * ny - c
        width = rng.uniform(0.004, 0.02) * W
        sign = rng.choice([-1, 1])
        t += sign * np.tanh(dist / width) * rng.uniform(0.01, 0.03)
        t += -np.exp(-(dist / (width * 0.25)) ** 2) * rng.uniform(0.02, 0.06)  # fold ridge
    fib = ndimage.gaussian_filter(rng.normal(0, 1, (H, W)), 1.2) * 0.02
    blot = ndimage.gaussian_filter(rng.normal(0, 1, (H, W)), W * 0.04) * 1.2
    return 1.0 + t - t.mean() + fib + blot * 0.03


def halftone(lumi, cell=7, angle=45):
    """Amplitude-modulated halftone: lightness 0..1 -> dot coverage 0..1."""
    H, W = lumi.shape
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    a = np.deg2rad(angle)
    u = (xx * np.cos(a) + yy * np.sin(a)) / cell
    v = (-xx * np.sin(a) + yy * np.cos(a)) / cell
    du, dv = u - np.round(u), v - np.round(v)
    r = np.sqrt(du ** 2 + dv ** 2)  # 0..0.707
    radius = np.sqrt(np.clip(1 - lumi, 0, 1)) * 0.62
    return np.clip((radius - r) * cell * 0.9 + 0.5, 0, 1)


def spray_edges(mask_f, W, strength=1.0, seed=11):
    """Soft spray-paint edges and speckles around a 0..1 mask."""
    rng = np.random.default_rng(seed)
    s = W / 1080
    halo = ndimage.gaussian_filter(mask_f, 9 * s) * 0.55 * strength
    near = ndimage.gaussian_filter(mask_f, 22 * s)
    speck = (rng.random(mask_f.shape) < near * 0.08).astype(float)
    speck = ndimage.gaussian_filter(speck, 0.7 * s) * 2.2
    core = ndimage.gaussian_filter(mask_f, 1.3 * s)
    rough = core * (0.85 + 0.15 * ndimage.gaussian_filter(rng.random(mask_f.shape), 1.5 * s))
    return np.clip(np.maximum(rough, halo) + speck * strength, 0, 1)


def drips(mask_f, W, n=9, seed=5, max_len=0.12):
    """Paint drips running down from random lower edges."""
    rng = np.random.default_rng(seed)
    H = mask_f.shape[0]
    out = np.zeros_like(mask_f)
    ys, xs = np.nonzero(mask_f > 0.6)
    if len(xs) == 0:
        return out
    for _ in range(n):
        i = rng.integers(len(xs))
        x = xs[i]
        col = np.nonzero(mask_f[:, x] > 0.6)[0]
        y = col.max()
        L = int(rng.uniform(0.02, max_len) * H)
        w = rng.uniform(3.0, 7.0) * W / 1080
        img = Image.new("L", (mask_f.shape[1], H), 0)
        d = ImageDraw.Draw(img)
        segs = 12
        for k in range(segs):  # drip tapers and wobbles slightly
            t0, t1 = k / segs, (k + 1) / segs
            ww = w * (1 - 0.55 * t0)
            xo = x + rng.normal(0, 0.4)
            d.line([(xo, y + L * t0), (xo, y + L * t1)], fill=255, width=max(1, int(ww)))
        d.ellipse([x - w * 0.3, y + L - w * 0.3, x + w * 0.3, y + L + w * 0.45], fill=255)  # small drop at the end
        out = np.maximum(out, np.asarray(img, float) / 255)
    return ndimage.gaussian_filter(out, 0.6)


def save_outputs(img, name, sub="3_Instagram-4x5"):
    """Never overwrites: if the name exists, _2, _3 ... is appended."""
    os.makedirs(os.path.join(PROJ, sub), exist_ok=True)
    p = os.path.join(PROJ, sub, name)
    stem, ext = os.path.splitext(p)
    k = 2
    while os.path.exists(p):
        p = f"{stem}_{k}{ext}"
        k += 1
    if ext.lower() in (".jpg", ".jpeg"):
        img.convert("RGB").save(p, quality=85)
    else:
        img.save(p, optimize=True)
    return p


