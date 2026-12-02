---
name: "creator-poster-design"
description: "Designs and reviews posters in the modern creator-poster style (marketing without the ad look), in Canva or as PNG. Use for 'poster', 'design like on Pinterest', 'motivational poster', 'analyse this design'."
---

# Creator Poster Design

Derived from 45 reference designs (Pinterest), sorted into three style families: A Cinematic Mantra, B Streetwear Editorial, C Typographic Poster. Background knowledge lives in the vault (`vault/README.md`).

**Division of labour with the other skills:** this skill decides style, concept and quality. Execution in Canva is covered by `canva-production`, generating AI base images in ComfyUI by `comfyui-image-generation`.

**Look up in the vault (only when needed, not up front):**
- Style overview and principles: `vault/style/style-guide.md`
- Streetwear techniques: `vault/style/streetwear-technique-analysis.md`
- General design rules with sources, before publishing: `vault/workflow/design-checklist.md`
- Cutting out for print: `vault/workflow/cutting-out-and-embedding.md`

Common denominator: marketing by creators rather than by the brand itself. It looks like an art print or a magazine cover, not like an ad. You would hang it on your wall.

Two use cases:
1. **Analyse**: rate a design with the checklist below.
2. **Design**: build a new design in one of the three style families, in Canva or locally as PNG.

Originality is mandatory: the references provide rules, not templates to trace. Real brand logos or names only if a fan/concept design is explicitly requested and it is clear that it will not be used commercially. Otherwise use own names and brands.

---

## 1. The three style families

### A. "Cinematic Mantra" (motivation, ~1/3 of the references)
One large cinematic photo plus a short sentence. Examples: climber in front of a summit ("aim high."), car in a motion-blur tunnel ("In the blur of life FOCUS"), player on the ball ("if you quit").
- **Image**: landscape or a single person, lots of sky/fog/darkness as text area. The person is often tiny (scale = meaning). Motion blur, film grain, depth of field.
- **Text**: 2–6 words, usually **lowercase with a full stop** ("lock in.", "find your focus."). Optional smaller subline in the same colour.
- **Type**: bold grotesque with tight tracking (Inter Tight, Manrope ExtraBold, Helvetica Now Display) OR a strong serif (DM Serif Display, Gloock). Variant: italic serif as lead-in + bold grotesque as main word ("Comfort is the enemy / of ambition").
- **Position**: in the calm area of the image, centred or on a third. Text may sit behind the subject or be swallowed by fog (depth).
- **Colour**: the type colour is **pulled from the image** (see section 3).

### B. "Streetwear Editorial" (fake campaign, ~1/2 of the references)
Model with hood/balaclava/ski goggles, brand or project name huge, layered with micro typography.
- **Image**: person frontal or in profile, face often covered (goggles, mask, blur). Cut out against a colour field or in a grainy environment.
- **Headline**: name fills the format, **behind the subject** (head/hood overlaps the letters). Typefaces: condensed grotesque caps (Bebas Neue, Anton, League Gothic), heavy slab (Alfa Slab One), 3D extrusion or graffiti.
- **Second layer**: white graffiti tag / spray lettering over or behind the subject, cropped.
- **Micro layer (the signature)**: tiny text blocks in mono or grotesque caps (Space Mono, IBM Plex Mono, Inter), widely tracked ("E S C A P E") or justified. Plus barcodes, coordinates, dates, "EST. 2026", "(01)", ®, crosshairs, thin frames around image details. They sit at edges and corners, never in the centre.
- **Colour**: either black-and-white/desaturated + **one** saturated accent (orange lenses, blue goggles), or a duotone look (everything blue, everything orange-red).
- **Texture**: grain, spray-mist edges, halftone, frosted-glass blur, crumpled paper.
- **Type echoes the subject**: render the headline in the colour and material of a garment (e.g. blue balloon lettering matching a blue beanie), so it feels part of the image.
- **Label fan concepts**: a note such as "Fan art, not affiliated · AI concept" as part of the micro text, not as a sticker.

### C. "Typographic Poster" (travel/car/editorial, ~1/6)
The typography is the image. Examples: "NEPAL" in huge condensed type over Everest, "Seasons" as a serif with one italic swap letter, "DRIFTING" stacked five times and liquefied.
- **Headline**: one word, bleeding off the edge or with exactly equal margins, narrow caps OR an elegant serif.
- **Letter swap**: one single letter in italic/script instead of the base face (Se*a*sons, *A*ll in.).
- **Data as decoration**: coordinates, altitude, weight, km/h small in corners or as a bottom line ("1198 KG · 340 KM/H · 800 HP").
- Lots of white space, clean margins, calm areas.
- **Chrome + type**: liquid 3D chrome flowing in front of and behind the letters, or one chrome word in front of a tone-on-tone word repeated 5–6×. Generate chrome lettering with Flux 3 Klein and check every word for spelling.
- QR codes, URLs and contact bars turn a typographic poster into a flyer: leave them out.

---

## 2. Typography rules

1. **Max. 2–3 typefaces**: one display face for the headline, one utility face (mono or grotesque) for micro text, optionally one script accent.
2. **Extreme size contrast**: headline at least 10×, often 20–30× the size of the small text. Avoid medium-sized text, it reads as advertising.
3. **Headline fills the format**: 70–100 % of the width, happily cropped or behind the subject.
4. **Tracking**: headlines tight (−2 to −5 %), small caps widely tracked (+20 to +100 %).
5. **Mantras small, brands/places big**: sentences in lowercase with a full stop; names and places in caps.
6. **Little text**: headline + at most one subline + micro info. Body copy only as tiny justified blocks that work as texture.
7. **No ad signals**: no "buy now", no price stickers, no buttons. Logo small in a corner or gone entirely. CTA, if needed, as micro text.

Free equivalents (Canva or Google Fonts):
| Role | Typefaces |
|---|---|
| Condensed caps | Bebas Neue, Anton, League Gothic, Oswald |
| Bold grotesque (mantra) | Inter Tight / Inter ExtraBold, Manrope, Montserrat Bold |
| Elegant serif | Playfair Display, DM Serif Display, Gloock, Bodoni Moda |
| Heavy slab | Alfa Slab One |
| Micro text | Space Mono, IBM Plex Mono, JetBrains Mono, Inter |
| Script accent | Pinyon Script, Great Vibes, brush/graffiti elements |
| Ultra-condensed (2026 trend) | Big Shoulders Display, Anton, League Gothic |
| Futuristic / Y2K (one word only) | Unbounded, Michroma, Orbitron, Tilt Warp |

Typefaces from Pinterest lists are often paid or free for personal use only. For sale and client work use only Google Fonts (OFL) or purchased licences. Lists with garbled names are AI-generated; those typefaces do not exist.

---

## 3. Type colour vs. background (measured)

Measured WCAG contrast of the headlines in the references:

| Design | Text | Background | Contrast |
|---|---|---|---|
| NEPAL | light grey | light grey sky | 1.8:1 |
| LOCKED IN. | #969699 | #DBDADD | 2.1:1 |
| never forget | #2952AC | #121D34 | 2.3:1 |
| of ambition | #FABFD2 | #BD5E89 | 2.6:1 |
| MCLAREN | #F1EBEC | #AD868E | 2.7:1 |
| if you quit | #BAA42D | #605412 | 3.0:1 |
| FOCUS | #BBAA9E | #67574C | 3.1:1 |
| aim high. | #264D64 | #9FC7D7 | 5.0:1 |
| YOU vs YOU | #283F50 | #9EBCD1 | 5.5:1 |
| NIKE | #D3CEB7 | #454441 | 6.2:1 |
| DANG | #E3AF04 | #2C282E | 7.2:1 |
| be better. | #A09D9A | #160906 | 7.3:1 |
| Seasons | #EEF4F5 | #3A4F55 | 7.7:1 |
| EVEREST | #F2F2F2 | #090909 | 17.8:1 |

Rules derived from this:
1. **Tone-on-tone is the signature**: half of the headlines sit at only 1.8–3.6:1. The type looks embedded rather than stuck on. Only allowed because the headline is huge.
2. **Pull the type colour from the image**: same hue as the background, only shifted in lightness (gold on olive, cobalt on navy, pink on magenta). For mountain images: use the colour of the dark shadow side as type on the bright sky.
3. **Contrast by size**:
   - Headline > 12 % of the image height: 1.8–4:1 allowed (style), never below 1.8.
   - Medium-sized headline: ≥ 3:1.
   - Subline and micro text: ≥ 4.5:1. Small text is never tone-on-tone.
4. **High contrast (≥ 7:1) only for** black-and-white layouts, caps blocks (EVEREST), or type on a calm, single-colour area.
5. **No pure #FFFFFF / #000000** on photos: use off-white (#F2EAE2, #EEF4F5) or deep navy/brown-black instead. Exception: hard B/W layouts.
6. **Legibility without boxes**: text goes into the calm image zone. No background boxes, no outlines, at most a soft gradient or fog.

Calculate contrast (Python):
```python
def lum(h):
    c = [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)
```

## 4. Colour overall

- **Muted rather than colourful**: almost half of the references (20 of 45) have an average saturation below 30 %. Colour grading unifies everything.
- **Three recurring palettes**:
  - *Ice blue/navy*: #0C324A · #1D5C7A · #9FC7D7 · #D1E3EF · near-black #0B0C12
  - *Ember orange/red*: #170A03 · #A43302 · #EB7523 · #F8B64B · cream #F8F5E4
  - *Monochrome grey*: #0C0C0C · #3A3A3B · #9E9FA2 · #DFDED8 + one accent (#F42632 red, #3A99D5 blue or #EB7523 orange)
- **Area ratio** about 60/30/10: base / second tone / accent (a starting value, not a law). The accent sits on the focal point (goggles, shoe, one word).
- Never mix warm and cold, except as a deliberate contrast (orange embers on black).
- **Palettes as lightness ladders**: most good palettes are steps within one colour family: darkest step = text, lightest = background, a middle step = area. Take only the hex values from palette presentations, not their gradients.

## 5. Composition

- Portrait 4:5 (Instagram 1080×1350) or 2:3/A format for posters; 9:16 for stories.
- One focal point, one main axis. The centre axis is allowed and common.
- **Headline position**: the vertical centre of the headline lies between 15 % and 55 % of the image height (references: 0.15–0.54, median ≈ 0.29). Measure before handing over.
- **No tangents**: type, subject and image edges (horizon, stair edge, window frame, image border) never "just touch". Either clear distance (≥ 3–4 % of the image height) or a clear, deliberate overlap. Measure descenders too.
- **Decide on symmetry**: if the photo is symmetrical, the type is centred too. Asymmetric type only on asymmetric images. For two-line headlines, put both lines and the subline on the same axis.
- **Legibility with overlap**: the subject must never cover a letter needed to read the word ("sho up."). Put the head into a word gap or only at the baseline; break into two lines if necessary.
- **Light logic**: if there is a visible light source, the headline gets lighter towards it (about ±20 %) so it looks lit within the scene.
- **Grading instead of boxes**: if the background behind the type is too bright or busy, darken the zone with a soft gradient/vignette. Darken bright, hard objects at the edges so they don't pull the eye away.
- **Small text automatically**: choose light or dark for subline/micro text depending on which gives the higher contrast against the measured background (≥ 4.5:1).
- **Don't stack**: headline, subline and subject don't all go into the same third. Only the head/silhouette may overlap the bottom of the headline.
- **Empty space needs content**: large empty areas only work if something happens in them (summit, light source, gradient). Otherwise crop tighter or set the headline larger.
- **Subject size**: a person in the foreground should be large enough to feel significant; if they look lost, tighten the crop.
- **Cutting out**: with a clean plate (same image without the person) via difference mask, otherwise rembg plus alpha matting and colour decontamination. No edge blur or hard erosion.
- **Depth layering**: background → headline → subject → micro text/tag. The subject in front of the headline is the strongest effect.
- **Margins**: micro text keeps equal distances to all edges (about 4–6 % of the width).
- Cut-out + blur/grain combined looks more premium than a smooth photo.

---

## 6. Analysis checklist

1. **First impression**: focal point, eye path, mood in three words, why it doesn't look like an ad.
2. **Style family**: A, B, C or a mix.
3. **Composition**: format, grid/axis, white space, layers, number of competing elements.
4. **Typography**: typeface (category) + free alternative, weight, tracking, case, number of typefaces, size ratio, type as an image element?
5. **Type colour vs. background**: hex of both colours, contrast (code above), colour relationship, how legibility is achieved.
6. **Colour overall**: 3–5 hex values with area share, saturation/lightness, grading.
7. **Image & texture**: photo/3D/collage, grain, blur, halftone, graphic elements.
8. **Marketing without the ad look**: where the brand sits, what the CTA looks like.
9. **Poster test**: legible from 3 m? Would it hang on a wall without context?
10. **Verdict**: what works, what to change (concrete, with values).

Measuring colours: palette via KMeans (k=5) on a downscaled image; type vs. background via KMeans (k=2) on a crop around the headline.

---

## 7. Design process

1. **Clarify the brief** (one question if unclear): topic/product, format, exact text, existing photos. If there's no photo, suggest: own photo, Canva image search or AI image.
   - **Intended use**: test/fan concept or commercial (sale, client work, paid ads)? Commercial → no model with a research-only licence; see the licence table in `comfyui-image-generation`.
   - **Real advertising?** Also apply the marketing checklist (ad labelling, CTA, AI disclosure).
2. **Choose the style family** and define a concept in 3–4 lines: palette (hex), headline typeface, micro typeface, position, contrast target. Only then build.
3. **Build**, depending on the tool:
   - **Canva** (connector): see `canva-production`. Hand over only the concept (style family, hex colours, typefaces, exact text, placement). Show a preview and get approval before `commit`.
   - **AI base image**: see `comfyui-image-generation`. Reserve space for the headline in the prompt and write "no text", unless lettering should deliberately be rendered. No generic "golden hour"; name a concrete light source.
   - **Locally as PNG** (exact typographic control): Python/PIL or HTML→PNG with the typefaces from section 2. Layers: background photo → grading → headline → cut-out subject → micro text → grain.
4. **Self-review** (section 8). Then a second round only to **refine**, not to add: instead of adding another element, ask how the existing ones can work better together (a principle from Anthropic's canvas-design skill).
5. Hand over the result with 1–2 sentences about the concept, plus the headline contrast value.

## 8. Quality check before handover

- [ ] Headline centre at 15–55 % of the image height; type and subject not stacked in the same third
- [ ] No tangents (type/horizon/edges); symmetry of the type matches the photo
- [ ] Every word stays fully legible despite overlaps
- [ ] Reviewed at full resolution, not only on downscaled overviews
- [ ] One headline message, max. 3 typefaces
- [ ] Size contrast headline : small text ≥ 10:1
- [ ] Headline contrast within the target range, small text ≥ 4.5:1 (calculated)
- [ ] Type colour comes from the image palette
- [ ] Palette ≤ 5 colours, one accent
- [ ] Nothing cropped unintentionally, micro text with equal margins
- [ ] No ad signals (buttons, prices, "buy now", big logo)
- [ ] Texture/grading unifies photo and type
- [ ] Poster test: works from a distance and without context
- [ ] No element taken directly from a reference
- [ ] AI image: believable head-to-body ratio, sky not blown out, no cold colour cast, series consistent in colour
- [ ] Text in the AI image checked letter by letter at full resolution
- [ ] Image source licensed for the intended use (commercial → no research-licence model; Canva elements not as a logo)
- [ ] When publishing: photorealistic AI images that could pass as real are labelled; paid collaborations labelled as "ad"
- [ ] New version saved as a new file, nothing overwritten
