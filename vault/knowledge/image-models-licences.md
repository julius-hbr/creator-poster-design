# Image Models – Licences and Model Choice

> **In short:** the licence decides before any setting. **Z-Image Turbo** (Apache 2.0) can be used commercially without reservation. **Flux 3 Klein** is free below **USD 5 M annual revenue**. **Qwen-Image 2.1** is **research and non-commercial only**. Canva AI output belongs to the user but may not be sold "as is" as a standalone image. Roles: **Z-Image = photo motifs**, **Klein = lettering, multi-reference, edits**, **Qwen 2.1 = private experiments**.

> Status: November 2026. Licences and model versions change within months; check against the source before a sold poster or client job. Not legal advice.

## Licence table
| Model | Licence | Commercial posters? | Commercially clean alternative |
|---|---|---|---|
| **Z-Image Turbo** | **Apache 2.0** [official] | **Yes** | – |
| **Qwen-Image 2.1** | **Qwen Research License**, "research and evaluation only" [official] | **No** | Qwen-Image v1 / Edit-2511 (Apache 2.0, but 20B and heavy on 8 GB) |
| **FLUX 3 Image Klein Base** | **FLUX Community License**, free below USD 5 M revenue [official]; details unconfirmed | Very likely yes; **read the licence text** | FLUX.2 [klein] 4B (Apache 2.0, ~13 GB VRAM) |
| **Canva AI** (Dream Lab) | Output belongs to the user, commercial on all plans [secondary] | Yes, but not sold "as is" as a standalone image; don't strip C2PA | – |

Notes:
- "Qwen-Image" is misleading: v1 (2025, 20B MMDiT) and Edit 2509/2511 are Apache 2.0, **2.1 is a new model** with a different licence.
- Flux Klein: according to reporting, the revenue limit counts **group revenue including affiliates**, not the project budget.
- Canva stock and fonts: never in a logo; fonts not outside Canva designs.

## Which model for which job
| Job | First choice | Second choice | Not | Why |
|---|---|---|---|---|
| Photo for a **sold poster / client job** | **Z-Image Turbo** | Flux Klein | Qwen 2.1 | licence |
| Cinematic photo (style A) | **Z-Image Turbo** | Flux Klein | – | photorealism, speed, long prompts |
| Streetwear editorial (style B) | Z-Image Turbo | Flux Klein (multi-reference for clothing) | – | |
| **AI lettering** (chrome, balloon, 3D, 1–3 words) | **Flux Klein** | Qwen 2.1 privately only | Z-Image for effect type | best commercial option for lettering |
| Typographic poster (style C) | **Real text in Canva/code** | Klein for one expressive word | AI for information text | baked-in text can't be corrected |
| **Local edit** (letter, background, clothing) | Flux Klein edit + mask re-compositing | – | – | edits are not pixel-stable |
| Moodboard, concept study, text test | Qwen 2.1 | any | – | strong at text, but research licence |
| Print size (A3+) | any of the above + **SeedVR2** | Tile ControlNet | direct 4K on 8 GB | speed, VRAM |

### Licence gate before every export
- [ ] What is the image for? Private / own social post / **sold or client**
- [ ] If sold or client: base image from Z-Image, Flux Klein (< USD 5 M) or an own photo, **not** Qwen 2.1
- [ ] Photorealistic people or real places: AI disclosure (EU AI Act, Art. 50)
- [ ] Model and file noted in the project (for later licence questions)

## Sources
- Z-Image-Turbo (Apache 2.0): https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- QwenLM/Qwen-Image-2.1 (Research License): https://github.com/QwenLM/Qwen-Image-2.1
- Qwen-Image v1: https://huggingface.co/Qwen/Qwen-Image
- Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- BFL, FLUX 3 Image Klein: https://bfl.ai/blog/flux-3-image-klein
- VentureBeat on the Klein licence: https://venturebeat.com/technology/black-forest-labs-opens-flux-3-image-klein-weights-with-free-commercial-use-limited-to-smaller-businesses
- BFL, FLUX.2 klein: https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence
- terms.law, Canva AI output rights: https://terms.law/ai-output-rights/canva/
