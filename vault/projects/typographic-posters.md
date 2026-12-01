# Case Study: Typographic Posters

A series of travel and editorial posters in **style family C** ("the typography is the image"), built by Claude with the skills in three rounds of feedback. Base photos: Z-Image Turbo; balloon lettering: Flux 3 Klein. Typography set in Python, every poster measured before handover.

![Examples](../../assets/examples.jpg)

## Concepts
| Poster | Principle | Technique |
|---|---|---|
| DOLOMITI | condensed caps + data decoration | the peaks stand **in front of** the type; tone-on-tone 2.2:1 taken from the shadow side |
| Riviera | serif with one italic swap letter (v) | two magazine-style micro columns, cream pulled from the car (3.7:1) |
| APEX | word stacked and liquefied | smoke shifts and swallows the type, letters like road paint with tyre marks showing through, car in front |
| TURBO | typography as the image + a spec line | chrome balloon lettering from Flux, bleeding off the edge |
| ATACAMA | serif across the full width with equal margins, script swap letter (C) | terracotta from the image, full-width data line; became the benchmark for style C |
| BONNEVILLE | black block, image window, caps block | rider and motorcycle break out of the window |
| INARI | letters set vertically | they get smaller and paler towards the vanishing point |
| CAPPADOCIA | serif caps | balloons cut out and placed in front of the type, 2.4:1 |
| PETRA | light serif inscription with soft shadow | scrim behind the type lifted contrast from 2.2 to 4.9:1 |
| UYUNI | headline reflected in the salt flat | reflection with gentle waves; headline kept clear of the horizon after cropping |
| ENDURANCE | night race, condensed type glows | light trails, 4 % distance to the tree line |
| DUNE | sand-satin balloons "DUNE" behind the head | the hood overlaps U/N slightly (97 % visible), soft shadow, heat shimmer, sand haze |
| FUJI, MATTERHORN | mountain posters | headline colour from the shadow side; mixed serif/italic for Matterhorn |
| NAMIB, TOSCANA, LIDO, FINISTERRE | landscape posters | TOSCANA stacked four times and fading into the haze; LIDO painted onto the sand |

## Measured targets (after feedback in round 2)
- Headline ink-centred within **±2 px**
- Headline centre at **24–42 %** of the image height
- Distance header line → headline ≤ 18 %
- Headline contrast **≥ 3:1 at the most critical point**
- No distorted typefaces

`scripts/layout_check.py` measures activity per third, the longest calm zone and the visual centre of gravity.

## Technique notes
- **Peaks in front of type**: sky mask (colour gradient + connected to the top edge), **enlarged by 5 px**, otherwise a light fringe remains at the rock edge.
- **APEX**: rembg also picks up the smoke → cut out the car only inside a bounding box; lay the smoke softly over the type instead.
- Z-Image prompts include "warm colour temperature, no cool cast, sky not blown out"; salt-flat variants were still too blue → sunset version used.
- Z-Image wrote characters and race numbers on torii gates and race cars despite the prompt → always check at full resolution and retouch. A shoe variant with a brand-like side stripe was discarded.
- **SIDE B** (record): label circle measured precisely; the record is not perfectly concentric, so the ring text follows the average.

## Rejected ideas (and why)
- PETRA as a chiselled relief inscription: looked grey and metallic, illegible on busy rock.
- Canyon walls in front of the type: the mask ate dark rock areas into the letters.
- LISBOA with houses in front of the type: automatic sky detection didn't separate the houses cleanly (only 47 % of the type visible).

Tools: `scripts/poster_lib.py` (type, masks, contrast), `scripts/comfy_queue.py` (base images), `scripts/layout_check.py` (measurement).
