"""Queue image jobs in ComfyUI (only POST /prompt, never interrupts or clears the queue, safe on a shared instance).

python comfy_queue.py jobs.json ids.json
jobs.json: [{"model": "zimage|qwen21|flux3", "prompt": "...", "neg": "...", "seed": 1, "w": 1088, "h": 1360,
             "prefix": "canva_design/xyz"}]
python comfy_queue.py --wait ids.json <target_folder>   # waits, copies the images, records timings
"""
import json, os, shutil, sys, time, urllib.request, uuid

URL = "http://127.0.0.1:8188"
OUT = os.environ.get("COMFYUI_OUTPUT", os.path.join("ComfyUI", "output"))  # output folder of your ComfyUI installation


def wf_for(j):
    m, w, h = j["model"], j.get("w", 1088), j.get("h", 1360)
    pos, neg, seed = j["prompt"], j.get("neg", ""), j["seed"]
    g = {"7": {"class_type": "EmptySD3LatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}}}
    if m == "zimage":
        g.update({
            "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "z_image_turbo_bf16.safetensors", "weight_dtype": "default"}},
            "2": {"class_type": "ModelSamplingAuraFlow", "inputs": {"model": ["1", 0], "shift": 3.0}},
            "3": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen_3_4b.safetensors", "type": "lumina2", "device": "default"}},
            "4": {"class_type": "VAELoader", "inputs": {"vae_name": "ae.safetensors"}},
        })
        steps, cfg, sampler, sched = j.get("steps", 9), j.get("cfg", 1.0), "res_multistep", "simple"
    elif m == "qwen21":
        g.update({
            "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "qwen_image_2.1_int8_convrot.safetensors", "weight_dtype": "default"}},
            "2": {"class_type": "QwenImage21Cache", "inputs": {"model": ["1", 0], "device": "auto", "dtype": "int8"}},
            "3": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3vl_8b_int8_convrot.safetensors", "type": "qwen_image", "device": "default"}},
            "4": {"class_type": "VAELoader", "inputs": {"vae_name": "qwen_image_2.1_vae_bf16.safetensors"}},
        })
        steps, cfg, sampler, sched = j.get("steps", 30), j.get("cfg", 3.5), "euler", "simple"
    elif m == "flux3":
        g.update({
            "2": {"class_type": "UNETLoader", "inputs": {"unet_name": "flux3-image-klein-base-int8-convrot.safetensors", "weight_dtype": "default"}},
            "3": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3vl_4b_int8_convrot.safetensors", "type": "flux3", "device": "default"}},
            "4": {"class_type": "VAELoader", "inputs": {"vae_name": "flux2-vae.safetensors"}},
        })
        steps, cfg, sampler, sched = j.get("steps", 40), j.get("cfg", 4.0), "euler", "simple"
    else:
        raise ValueError(m)
    if m == "qwen21":
        g["5"] = {"class_type": "TextEncodeQwenImage21", "inputs": {"clip": ["3", 0], "prompt": pos, "negative_prompt": neg,
                                                                     "resolution": 1024, "vae": ["4", 0]}}
        posr, negr = ["5", 0], ["5", 1]
    else:
        g["5"] = {"class_type": "CLIPTextEncode", "inputs": {"clip": ["3", 0], "text": pos}}
        g["6"] = {"class_type": "CLIPTextEncode", "inputs": {"clip": ["3", 0], "text": neg}}
        posr, negr = ["5", 0], ["6", 0]
    for i, name in enumerate(j.get("refs", []), start=1):  # image references (already uploaded)
        g[f"20{i}"] = {"class_type": "LoadImage", "inputs": {"image": name}}
        if m == "qwen21":
            g["5"]["inputs"][f"images.image_{i}"] = [f"20{i}", 0]
        else:
            g[f"21{i}"] = {"class_type": "VAEEncode", "inputs": {"pixels": [f"20{i}", 0], "vae": ["4", 0]}}
            g[f"22{i}"] = {"class_type": "ReferenceLatent", "inputs": {"conditioning": posr, "latent": [f"21{i}", 0]}}
            posr = [f"22{i}", 0]
    g["8"] = {"class_type": "KSampler", "inputs": {"model": ["2", 0], "seed": seed, "steps": steps, "cfg": cfg,
              "sampler_name": sampler, "scheduler": sched, "positive": posr, "negative": negr,
              "latent_image": ["7", 0], "denoise": 1.0}}
    g["9"] = {"class_type": "VAEDecode", "inputs": {"samples": ["8", 0], "vae": ["4", 0]}}
    g["10"] = {"class_type": "SaveImage", "inputs": {"images": ["9", 0], "filename_prefix": j["prefix"]}}
    if j.get("hires"):  # second pass: upscale the latent and sharpen with low denoise
        g["11"] = {"class_type": "LatentUpscaleBy", "inputs": {"samples": ["8", 0], "upscale_method": "bislerp",
                                                               "scale_by": float(j["hires"])}}
        g["12"] = {"class_type": "KSampler", "inputs": {"model": ["2", 0], "seed": seed + 1, "steps": j.get("hires_steps", 8),
                   "cfg": cfg, "sampler_name": sampler, "scheduler": sched, "positive": posr, "negative": negr,
                   "latent_image": ["11", 0], "denoise": j.get("hires_denoise", 0.35)}}
        g["13"] = {"class_type": "VAEDecodeTiled", "inputs": {"samples": ["12", 0], "vae": ["4", 0], "tile_size": 768,
                                                               "overlap": 64, "temporal_size": 64, "temporal_overlap": 8}}
        g["14"] = {"class_type": "SaveImage", "inputs": {"images": ["13", 0], "filename_prefix": j["prefix"] + "_hires"}}
    return g


def upload(path):
    """Upload a reference image to ComfyUI/input/canva_design (never overwrites other files)."""
    import mimetypes
    b = "----cd" + uuid.uuid4().hex
    name = os.path.basename(path)
    body = (f"--{b}\r\nContent-Disposition: form-data; name=\"subfolder\"\r\n\r\ncanva_design\r\n"
            f"--{b}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{name}\"\r\n"
            f"Content-Type: {mimetypes.guess_type(name)[0] or 'image/png'}\r\n\r\n").encode() + open(path, "rb").read() + f"\r\n--{b}--\r\n".encode()
    req = urllib.request.Request(URL + "/upload/image", data=body, headers={"Content-Type": f"multipart/form-data; boundary={b}"})
    r = json.load(urllib.request.urlopen(req, timeout=60))
    return f"{r['subfolder']}/{r['name']}" if r.get("subfolder") else r["name"]


def post(wf, client):
    req = urllib.request.Request(URL + "/prompt", data=json.dumps({"prompt": wf, "client_id": client}).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        raise SystemExit(f"HTTP {e.code}: {e.read().decode()[:2000]}")


def queue(jobs_file, ids_file):
    jobs = json.load(open(jobs_file, encoding="utf-8-sig"))
    client = str(uuid.uuid4())
    ids = json.load(open(ids_file)) if os.path.exists(ids_file) else []
    for j in jobs:
        if j.get("ref_files"):
            j["refs"] = [upload(p) for p in j["ref_files"]]
        r = post(wf_for(j), client)
        ids.append({"id": r["prompt_id"], "job": j})
        print(j["prefix"], r["prompt_id"], "#", r.get("number"), flush=True)
    json.dump(ids, open(ids_file, "w"), indent=1)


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
            ts = {m[0]: m[1].get("timestamp") for m in st.get("messages", []) if isinstance(m, list) and len(m) == 2}
            dur = None
            if ts.get("execution_start") and (ts.get("execution_success") or ts.get("execution_error")):
                dur = round(((ts.get("execution_success") or ts.get("execution_error")) - ts["execution_start"]) / 1000, 1)
            files = [im for o in h[pid].get("outputs", {}).values() for im in o.get("images", [])]
            for im in files:
                shutil.copy2(os.path.join(OUT, im.get("subfolder", ""), im["filename"]), os.path.join(dst, im["filename"]))
            done[pid] = {"status": st.get("status_str"), "files": [f["filename"] for f in files], "sec": dur,
                         "model": e["job"]["model"], "prefix": e["job"]["prefix"]}
            if st.get("status_str") == "error":
                done[pid]["error"] = [m for m in st.get("messages", []) if m[0] == "execution_error"][:1]
            print(json.dumps(done[pid], ensure_ascii=False)[:600], flush=True)
        time.sleep(15)
    json.dump(done, open(ids_file.replace(".json", "_result.json"), "w"), indent=1)
    print("DONE" if len(done) == len(ids) else "TIMEOUT", len(done), "/", len(ids))


if __name__ == "__main__":
    if sys.argv[1] == "--wait":
        wait(sys.argv[2], sys.argv[3])
    else:
        queue(sys.argv[1], sys.argv[2])

