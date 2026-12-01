# Case Study: DIALED – Fashion Campaign

How the skills can produce advertising for a fashion brand without it looking like an ad. **DIALED** is a fictional streetwear brand; the campaign "COLD SEASON 26" consists of four motifs in **style family B** (streetwear editorial), each with a different type technique.

![DIALED campaign](../../assets/dialed-campaign.jpg)

## (01) Cold Season – the key visual
- Person in an orange down jacket, hood, balaclava and mirrored ski goggles on a snowy ridge in fog.
- Headline "DIALED" in **Anton**, caps, 92 % of the image width, tracking −2 %. The hood overlaps the bottom of "A" and "L".
- Headline colour pulled from the sky: #778FA6 on #C1D9F1, **contrast 2.31:1** (tone-on-tone).
- Micro text in **Space Mono**: "(01) — COLD SEASON 26" / "EST. 2026" at the top, coordinates + "ALT. 2962 M · −18 °C" at the bottom, tagline "built for the hours nobody sees.", barcode "FW/26". Contrast 4.8–15:1, light/dark chosen automatically.
- Grading cold and desaturated, the jacket remains the only accent. Navy shadows, light vignette, a navy gradient at the bottom instead of a box, film grain.
- **Legibility is measured per letter** (share covered by the subject): at most 27 % for the "L"; its foot stays visible.
- Crop decision: uncropped, the head sat so high that a legible headline would have touched the top micro text (tangent). Cropping to 86 % moved the head down and made the person larger.

## (02)–(04) Effect typography
| No. | Technique | Measurements |
|---|---|---|
| (02) LIQUID | "DIALED" stacked 5× (Archivo Black). The top line is sharp, the lines below increasingly melt: noise/wave displacement plus line-by-line smearing against the riding direction. The snowboarder rides in front of the type | sharp line 16.7:1 on night sky, 0 % covered; micro text 7.6–18.9:1 |
| (03) CHROME | Inflated chrome balloon letters rendered by Flux 3 Klein (all 6 seeds spelled correctly), photo from Z-Image Turbo. The balloons float above the snowfield; hood and head push in front of A/L (2.6 % of the letter area covered). Reflections matched to the sky, snowflakes in the foreground | micro text 8.8–10.6:1 |
| (04) SPRAY | Orange-red duotone, halftone (stronger in the background), crumpled paper, white spray tag "cold" behind the subject and "26" above it, with drips. Headline in Alfa Slab One with a letter swap: the A in Pinyon Script. Sticker "EST. 2026", crosshairs and brackets around the goggles | headline 2.6:1 (tone-on-tone), micro text 6.3–12.8:1, sticker 16.6:1 |

The same system also produced the "Night Court" poster for a fictional sub-line "DIALED® HOOPS" (orange foil balloons under a floodlight, spray tag "LATE").

## Refinement round (nothing added)
- 02: darker navy gradient at the bottom instead of a grey veil.
- 03: brackets and labels moved onto the same 5 % margins as everything else; justified text block smaller so it works as texture.
- 04: warmer headline (peach instead of grey-cream); "FIG. 04" moved off the bright lens (was 2.0:1); sticker moved away from the paint drips (tangent removed).

## Lessons
- Liquid type: the middle line was covered by the rider ("DI ED"), so the **top** line is the sharp one and it melts downwards.
- A red studio photo needs brightness from the max channel for a duotone; pure luminance turns everything almost black.
- Latent hires passes create ghost edges with Qwen 2.1 → use a dedicated upscaler (SeedVR2) instead.

## Honest weaknesses
- 03: the photo reads more like a frontal catalogue shot than a campaign; the bottom balloon edges are slightly translucent from the cut-out.
- 04: the runners on the tag still look a bit "drawn"; the tag is a marker font, not real graffiti.
- 02: the stripes read more as glitch than liquid; real "liquid" would need a swirl along the riding line.

## Licence note
The base images of (02) and (04) come from Qwen-Image 2.1 (research licence), so these two motifs are **non-commercial concept work**. (01) and (03) use commercially licensed models.

Techniques used here (micro text, halftone, spray edges, crumpled paper, grain) are building blocks in `scripts/poster_lib.py`.
