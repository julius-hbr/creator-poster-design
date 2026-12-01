# Creator Poster Design · Claude Skills for Editorial Poster Design

![Claude Skills](https://img.shields.io/badge/Claude-Agent%20Skills-D97757)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![ComfyUI](https://img.shields.io/badge/ComfyUI-local-1f1f1f)
![Canva](https://img.shields.io/badge/Canva-Connector-00C4CC)

A set of **three Claude skills** that let Claude independently concept, build and quality-check posters in the style of modern creator and editorial design: from the concept and the AI base image to the finished print and Instagram file. The rules behind them are not guessed; they were **measured** from 45 reference designs.

![Examples created with the skills](assets/examples.jpg)
<sub>18 examples made entirely with the skills: concept, image generation, typography and quality check.</sub>

---

## The problem

AI image models produce beautiful photos, but a good poster comes from the decisions made afterwards: which typeface, how big, in which colour, exactly where, and when is it done? Without fixed rules, results feel arbitrary or look like ads. These skills hand those decisions to Claude in a way that is **repeatable and verifiable**.

## How it works

```mermaid
flowchart LR
    A[Brief] --> B["creator-poster-design<br/>style family, palette,<br/>typefaces, contrast target"]
    B --> C["comfyui-image-generation<br/>model choice with licence check,<br/>prompt, inpainting, upscaling"]
    C --> D{"Image review<br/>hands, objects,<br/>proportions"}
    D -- local defect --> C
    D -- ok --> E["Typography<br/>Python or<br/>canva-production"]
    E --> F{"Quality check<br/>contrast, centring,<br/>tangents, legibility"}
    F -- failed --> E
    F -- passed --> G[Export<br/>Instagram 4:5 + print]
```

| Skill | Role |
|---|---|
| [**creator-poster-design**](skills/creator-poster-design/SKILL.md) | The *what*: three style families, typography rules, measured contrast values, composition, an analysis checklist and a 19-point quality check before handover |
| [**comfyui-image-generation**](skills/comfyui-image-generation/SKILL.md) | AI base images in a local ComfyUI instance: licence check before choosing a model, proven settings per model, prompts structured like a camera brief, targeted repair instead of regenerating |
| [**canva-production**](skills/canva-production/SKILL.md) | The *how* in Canva: formats and safe zones, building through the Canva connector, export for Instagram and print, licence pitfalls |

The skills are deliberately short and point to a [knowledge vault](vault/) for background: style guide, workflow notes, case studies and model licences.

## What the skills define

A few of the rules that came out of measuring the references:

| Area | Rule |
|---|---|
| **Contrast** | Tone-on-tone headlines at only 1.8–4 : 1 are allowed when the type is huge. Small text always needs ≥ 4.5 : 1 (WCAG). |
| **Colour** | The type colour is pulled from the image: same hue, only shifted in lightness. At most 5 colours, one accent. |
| **Size** | Headline at least 10× the size of the small text. Medium-sized text reads as advertising and is avoided. |
| **Position** | Headline centre at 15–55 % of the image height (median of the references: 29 %). No tangents between type, subject and edges. |
| **Depth** | Background → headline → subject → micro text. The subject may overlap the type but never make a letter illegible. |
| **Image models** | Photos with Z-Image Turbo (Apache 2.0), lettering with Flux 3 Klein. Research-licence models only for non-commercial tests. |
| **Verification** | Every rule is measured after building, not just eyeballed. Defects in the AI image are repaired locally via inpainting. |

### The three style families

| Family | Characteristics |
|---|---|
| **A · Cinematic Mantra** | One cinematic photo, one short sentence in lowercase with a full stop, type colour taken from the image |
| **B · Streetwear Editorial** | Brand name huge behind the subject, micro typography with coordinates, barcodes and dates |
| **C · Typographic Poster** | The typography is the image: one word, a swapped letter, data as a design element |

## Case study: a fashion campaign

How the skills create advertising for a fashion brand without it looking like an ad. **DIALED** is a fictional streetwear brand; its campaign "COLD SEASON 26" uses four motifs, each with a different type technique: tone-on-tone, liquid, chrome balloons and spray halftone.

![DIALED campaign](assets/dialed-campaign.jpg)

Concept, measurements and lessons learned: [DIALED case study](vault/projects/dialed-fashion-campaign.md) · [Typographic posters case study](vault/projects/typographic-posters.md)

## Usage

**Claude.ai / Claude Desktop:** zip each skill folder and upload it in the settings under *Skills*.

**Claude Code:** copy the skill folders to `~/.claude/skills/`.

```bash
git clone https://github.com/julius-hbr/creator-poster-design.git
cp -r creator-poster-design/skills/* ~/.claude/skills/
```

Then a request like *"Design a typographic poster about the Atacama desert in 4:5"* is enough. Claude chooses the style family, defines palette and typefaces, generates the base image, sets the typography and checks the result against the checklist.

Image generation requires a local [ComfyUI](https://github.com/comfyanonymous/ComfyUI) installation; the Canva workflow requires the Canva connector.

## Repository

```
├── skills/     The three Claude skills (one SKILL.md each)
├── scripts/    Python toolkit: building blocks, an example poster, measurement, ComfyUI
├── vault/      Knowledge vault: style guide, workflow, case studies, model licences
└── assets/     Example overviews
```

**Tools:** Claude (Agent Skills) · Python (Pillow, NumPy, SciPy, scikit-learn, rembg, pymatting) · ComfyUI (Z-Image Turbo, Flux 3 Klein, SeedVR2) · Canva · Obsidian

---

## Notes

- The photos in the examples are **AI-generated**. Concept, typography, colour and quality checks come from the workflow described here.
- DIALED is a fictional brand. Two of its motifs use base images from a research-licensed model and are non-commercial concept work.
- The reference designs the rules were derived from are **not** included for copyright reasons; the analyses describe them only in words and measurements.
- Licence: code under MIT; skills, texts and images all rights reserved. See [LICENSE.md](LICENSE.md).
