"""Upscale photos for print (ComfyUI, only queues, never interrupts).

python upscale_queue.py seedvr2|esrgan <image.png> [<image2.png> ...] --scale 2 --out <folder>
- seedvr2: SeedVR2 3B int8 (Apache 2.0), 1 step, lab colour match: realistic detail, about 1-3 min
- esrgan : Real-ESRGAN x4plus (BSD-3), then reduced to --scale: fast, slightly smoother
Result: <name>_<model>_<scale>x.png in the target folder (nothing is overwritten).
"""
import argparse, json, os, shutil, time, urllib.request, uuid
from comfy_queue import upload, post, URL, OUT


def wf_seedvr2(img, scale, seed, prefix):
    return {
        "1": {"class_type": "LoadImage", "inputs": {"image": img}},
        "2": {"class_type": "ResizeImageMaskNode", "inputs": {"input": ["1", 0], "resize_type": "scale by multiplier",
                                                              "resize_type.multiplier": float(scale), "scale_method": "lanczos"}},
        "3": {"class_type": "SeedVR2Preprocess", "inputs": {"resized_images": ["2", 0]}},
        "4": {"class_type": "VAELoader", "inputs": {"vae_name": "seedvr2_ema_vae_fp16.safetensors"}},
        "5": {"class_type": "UNETLoader", "inputs": {"unet_name": "seedvr2_3b_int8_convrot.safetensors", "weight_dtype": "default"}},
        "6": {"class_type": "VAEEncodeTiled", "inputs": {"pixels": ["3", 0], "vae": ["4", 0], "tile_size": 512, "overlap": 128,
                                                         "temporal_size": 64, "temporal_overlap": 8}},
        "7": {"class_type": "SeedVR2Conditioning", "inputs": {"model": ["5", 0], "vae_conditioning": ["6", 0]}},
        "8": {"class_type": "KSampler", "inputs": {"model": ["5", 0], "positive": ["7", 0], "negative": ["7", 1], "latent_image": ["6", 0],
                                                   "seed": seed, "steps": 1, "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple", "denoise": 1.0}},
        "9": {"class_type": "VAEDecodeTiled", "inputs": {"samples": ["8", 0], "vae": ["4", 0], "tile_size": 512, "overlap": 128,
                                                         "temporal_size": 64, "temporal_overlap": 8}},
        "10": {"class_type": "SeedVR2PostProcessing", "inputs": {"images": ["9", 0], "original_resized_images": ["2", 0],
                                                                 "color_correction_method": "lab"}},
        "11": {"class_type": "SaveImage", "inputs": {"images": ["10", 0], "filename_prefix": prefix}},
    }


def wf_esrgan(img, scale, prefix):
    return {
        "1": {"class_type": "LoadImage", "inputs": {"image": img}},
        "2": {"class_type": "UpscaleModelLoader", "inputs": {"model_name": "RealESRGAN_x4plus.pth"}},
        "3": {"class_type": "ImageUpscaleWithModel", "inputs": {"upscale_model": ["2", 0], "image": ["1", 0]}},
        "4": {"class_type": "ImageScaleBy", "inputs": {"image": ["3", 0], "upscale_method": "lanczos", "scale_by": scale / 4}},
        "5": {"class_type": "SaveImage", "inputs": {"images": ["4", 0], "filename_prefix": prefix}},
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("model", choices=["seedvr2", "esrgan"]); ap.add_argument("images", nargs="+")
    ap.add_argument("--scale", type=float, default=2.0); ap.add_argument("--out", required=True); ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    client = str(uuid.uuid4()); jobs = []
    for p in a.images:
        stem = os.path.splitext(os.path.basename(p))[0]
        prefix = f"canva_design/upscale/{stem}_{a.model}_{a.scale:g}x"
        wf = wf_seedvr2(upload(p), a.scale, a.seed, prefix) if a.model == "seedvr2" else wf_esrgan(upload(p), a.scale, prefix)
        r = post(wf, client); jobs.append((r["prompt_id"], stem)); print(stem, r["prompt_id"], "#", r.get("number"), flush=True)
    os.makedirs(a.out, exist_ok=True)
    done, t0 = set(), time.time()
    while len(done) < len(jobs) and time.time() - t0 < 3600:
        for pid, stem in jobs:
            if pid in done:
                continue
            h = json.load(urllib.request.urlopen(f"{URL}/history/{pid}", timeout=20))
            if pid not in h:
                continue
            st = h[pid].get("status", {})
            for o in h[pid].get("outputs", {}).values():
                for im in o.get("images", []):
                    dst = os.path.join(a.out, f"{stem}_{a.model}_{a.scale:g}x.png"); k = 2
                    while os.path.exists(dst):
                        dst = os.path.join(a.out, f"{stem}_{a.model}_{a.scale:g}x_{k}.png"); k += 1
                    shutil.copy2(os.path.join(OUT, im.get("subfolder", ""), im["filename"]), dst)
                    print("ok", dst, flush=True)
            if st.get("status_str") == "error":
                print("ERROR", stem, [m for m in st.get("messages", []) if m[0] == "execution_error"][:1], flush=True)
            done.add(pid)
        time.sleep(5)
    print("DONE", len(done), "/", len(jobs))


if __name__ == "__main__":
    main()
