# Design Process

1. **Clarify the brief**: topic, format, exact text (headline, subline), existing photos. If there is no photo: own photo, Canva image search or an AI image. For cut-outs, generate a clean plate without the person at the same time.
2. **Choose the style family** ([style guide](../style/style-guide.md)) and fix the concept in 3–4 lines: palette (hex), headline typeface, micro typeface, position, contrast target. Only then build.
3. **Build**
   - **Canva**: Claude creates designs through the Canva connector (`generate-design` with a very precise description: style family, hex colours, typeface names, exact text, placement, "no ad look, no buttons, editorial poster style, film grain"), then refines them with `edit-design`. Show a preview and get approval before saving.
   - **Locally as PNG** (when the typography has to sit exactly): Python/PIL. Layers: photo → grading → headline → cut-out subject → micro text → grain.
4. **Self-review** with the list below. Then one round of **refining only**, nothing added.
5. **Save** in the project folder and update the project note. Never overwrite or delete an existing file; new versions get a new version number (v2, v3 …). If a name already exists, the script appends `_2`, `_3` (`poster_lib.save_outputs`).

## Quality check before handover
- [ ] Headline centre at 15–55 % of the image height; type and subject not stacked in the same third
- [ ] No tangents; symmetry of the type matches the photo
- [ ] Every word legible despite overlaps
- [ ] Checked at full resolution, not only downscaled
- [ ] One headline message, max. 3 typefaces
- [ ] Size contrast headline : small text ≥ 10:1
- [ ] Headline contrast within the target range, small text ≥ 4.5:1 (calculated)
- [ ] Type colour comes from the image palette and visibly appears in the image; palette ≤ 5 colours, one accent
- [ ] Micro text with equal margins, nothing cropped unintentionally
- [ ] No ad signal
- [ ] Texture/grading unifies photo and type
- [ ] Poster test: does it work from 3 m and without context?
- [ ] No element taken directly from a reference
- [ ] AI photo: believable head-to-body proportions, no blown-out backgrounds, sky with detail
- [ ] Type techniques vary: balloon/chrome lettering only occasionally, not as a default
- [ ] Colour temperature consistent across a series (no single image noticeably colder)
- [ ] Nothing overwritten

See also: the general [design checklist](design-checklist.md).
