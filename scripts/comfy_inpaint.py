"""Local inpainting with Z-Image Turbo in a shared ComfyUI instance (only POST /prompt, never interrupts or clears).

Per job:
  1. Cut the crop (box) from the base image and upscale it 2x (more pixels for hands and details).
  2. Optional: classically retouch the areas in "erase" first (biharmonic), so the model does not pick up
     the old defect again (e.g. a handle that is too long).
  3. Soft mask (shapes + Gaussian) -> ComfyUI: VAEEncode + SetLatentNoiseMask + DifferentialDiffusion,
     same settings as comfy_queue.py (AuraFlow shift 3, res_multistep/simple, 9 steps, cfg 1), denoise per job.
  4. Scale the result back down and blend it into the untouched original with the same soft mask.

python comfy_inpaint.py queue jobs.json ids.json        # upload crops + masks, queue one job per seed
python comfy_inpaint.py wait ids.json <target_folder>   # wait, blend results back, save candidates + comparison

jobs.json: [{"name": "hands", "basis": "base.png", "box": [x0,y0,x1,y1], "scale": 2,
             "mask": [{"ellipse": [x0,y0,x1,y1]} | {"line": [[x,y],...], "w": px} | {"poly": [[x,y],...]}],
             "erase": [...same shapes...], "feather": 6, "denoise": 0.75, "seeds": [1,2,3,4],
             "prompt": "...", "prefix": "canva_design/inpaint/hands"}]
Coordinates always refer to the original image. Nothing is overwritten (candidates carry seed + denoise in their name).
"""
import json, os, shutil, sys, time, urllib.request, uuid
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comfy_queue import URL, OUT, upload, post  # reuse helpers only


def draw_shapes(size, shapes, scale=1.0, off=(0, 0)):
    m = Image.new("L", size, 0)
    d = ImageDraw.Draw(m)
    tr = lambda p: ((p[0] - off[0]) * scale, (p[1] - off[1]) * scale)
    for s in shapes:
        if "ellipse" in s:
            x0, y0, x1, y1 = s["ellipse"]
            d.ellipse([*tr((x0, y0)), *tr((x1, y1))], fill=255)
        elif "line" in s:
            pts = [tr(p) for p in s["line"]]
            w = int(round(s["w"] * scale))
            d.line(pts, fill=255, width=w, joint="curve")
            for p in pts:
                d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=255)
        elif "poly" in s:
            d.polygon([tr(p) for p in s["poly"]], fill=255)
    return m


def soft(m, feather):
    return m.filter(ImageFilter.GaussianBlur(feather)) if feather else m


def erased_cut(j):
    """Crop (box) at original scale, optionally with the "erase" areas retouched first."""
    img = Image.open(j["basis"]).convert("RGB")
    x0, y0, x1, y1 = j["box"]
    cut = img.crop((x0, y0, x1, y1))
    if j.get("erase"):
        from skimage.restoration import inpaint_biharmonic
        em = np.asarray(draw_shapes(cut.size, j["erase"], 1.0, (x0, y0))) > 127
        a = np.asarray(cut, float) / 255
        a = inpaint_biharmonic(a, em, channel_axis=-1)
        # add grain back so the area does not look smooth
        from scipy import ndimage
        g = np.asarray(cut, float).mean(2) / 255
        hp = (g - ndimage.gaussian_filter(g, 1.5))[~em]
        sd = 1.4826 * np.median(np.abs(hp - np.median(hp)))  # robust: edges do not count as grain
        nz = ndimage.gaussian_filter(np.random.default_rng(7).normal(0, 1, em.shape), 0.8)
        a[em] += (nz * sd / nz.std())[em][:, None]
        cut = Image.fromarray((np.clip(a, 0, 1) * 255).round().astype(np.uint8))
    return cut


def prepare(j, workdir):
    x0, y0, x1, y1 = j["box"]
    sc = j.get("scale", 2)
    W, H = (x1 - x0) * sc, (y1 - y0) * sc
    assert W % 16 == 0 and H % 16 == 0, f"box*scale must be divisible by 16: {W}x{H}"
    cut = erased_cut(j)
    big = cut.resize((W, H), Image.LANCZOS)
    mask = soft(draw_shapes((W, H), j["mask"], sc, (x0, y0)), j.get("feather", 6) * sc)
    os.makedirs(workdir, exist_ok=True)
    pi = os.path.join(workdir, f"{j['name']}_crop.png")
    pm = os.path.join(workdir, f"{j['name']}_mask.png")
    big.save(pi)
    mask.save(pm)
    return pi, pm, (W, H)


def wf(j, img_name, mask_name, seed):
    return {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "z_image_turbo_bf16.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "ModelSamplingAuraFlow", "inputs": {"model": ["1", 0], "shift": 3.0}},
        "15": {"class_type": "DifferentialDiffusion", "inputs": {"model": ["2", 0]}},
        "3": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen_3_4b.safetensors", "type": "lumina2", "device": "default"}},
        "4": {"class_type": "VAELoader", "inputs": {"vae_name": "ae.safetensors"}},
        "5": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["3", 0], "text": j["prompt"]}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["3", 0], "text": ""}},
        "20": {"class_type": "LoadImage", "inputs": {"image": img_name}},
        "21": {"class_type": "LoadImage", "inputs": {"image": mask_name}},
        "22": {"class_type": "ImageToMask", "inputs": {"image": ["21", 0], "channel": "red"}},
        "23": {"class_type": "VAEEncode", "inputs": {"pixels": ["20", 0], "vae": ["4", 0]}},
        "24": {"class_type": "SetLatentNoiseMask", "inputs": {"samples": ["23", 0], "mask": ["22", 0]}},
        "8": {"class_type": "KSampler", "inputs": {"model": ["15", 0], "seed": seed, "steps": 9, "cfg": 1.0,
              "sampler_name": "res_multistep", "scheduler": "simple", "positive": ["5", 0], "negative": ["6", 0],
              "latent_image": ["24", 0], "denoise": j["denoise"]}},
        "9": {"class_type": "VAEDecode", "inputs": {"samples": ["8", 0], "vae": ["4", 0]}},
        "10": {"class_type": "SaveImage", "inputs": {"images": ["9", 0], "filename_prefix": f"{j['prefix']}_s{seed}_d{int(j['denoise']*100)}"}},
    }


def queue(jobs_file, ids_file):
    jobs = json.load(open(jobs_file, encoding="utf-8-sig"))
    workdir = os.path.join(os.path.dirname(os.path.abspath(ids_file)), "inpaint_input")
    ids = json.load(open(ids_file)) if os.path.exists(ids_file) else []
    client = str(uuid.uuid4())
    for j in jobs:
        pi, pm, _ = prepare(j, workdir)
        ni, nm = upload(pi), upload(pm)
        for seed in j["seeds"]:
            r = post(wf(j, ni, nm, seed), client)
            ids.append({"id": r["prompt_id"], "job": j, "seed": seed})
            print(j["name"], seed, r["prompt_id"], "#", r.get("number"), flush=True)
    json.dump(ids, open(ids_file, "w"), indent=1)


def composite(j, gen_path, dst):
    img = Image.open(j["basis"]).convert("RGB")
    x0, y0, x1, y1 = j["box"]
    w, h = x1 - x0, y1 - y0
    gen = Image.open(gen_path).convert("RGB").resize((w, h), Image.LANCZOS)
    m = soft(draw_shapes((w, h), j["mask"], 1.0, (x0, y0)), j.get("feather", 6))
    out = img.copy()
    # outside the mask: the original, or the retouched version (so the old defect stays gone)
    out.paste(Image.composite(gen, erased_cut(j), m), (x0, y0))
    out.save(dst)
    return out


def wait(ids_file, dst, limit_s=2700):
    ids = json.load(open(ids_file))
    os.makedirs(dst, exist_ok=True)
    t0, done = time.time(), {}
    while len(done) < len(ids) and time.time() - t0 < limit_s:
        for e in ids:
            pid = e["id"]
            if pid in done:
                continue
            h = json.load(urllib.request.urlopen(f"{URL}/history/{pid}", timeout=20))
            if pid not in h:
                continue
            st = h[pid].get("status", {})
            files = [im for o in h[pid].get("outputs", {}).values() for im in o.get("images", [])]
            res = {"status": st.get("status_str"), "name": e["job"]["name"], "seed": e["seed"], "files": []}
            for im in files:
                src = os.path.join(OUT, im.get("subfolder", ""), im["filename"])
                raw = os.path.join(dst, "roh_" + im["filename"])
                shutil.copy2(src, raw)
                comp = os.path.join(dst, f"{e['job']['name']}_s{e['seed']}_d{int(e['job']['denoise']*100)}_eingesetzt.png")
                composite(e["job"], raw, comp)
                res["files"].append(comp)
            if st.get("status_str") == "error":
                res["error"] = [m for m in st.get("messages", []) if m[0] == "execution_error"][:1]
            done[pid] = res
            print(json.dumps(res, ensure_ascii=False)[:500], flush=True)
        time.sleep(10)
    json.dump(done, open(ids_file.replace(".json", "_result.json"), "w"), indent=1)
    print("DONE" if len(done) == len(ids) else "TIMEOUT", len(done), "/", len(ids))


if __name__ == "__main__":
    if sys.argv[1] == "queue":
        queue(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "wait":
        wait(sys.argv[2], sys.argv[3])
