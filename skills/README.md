# Claude Skills

Three [Agent Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) for Claude that define the division of labour in this project. Each skill is a `SKILL.md` with a name and description in its header; Claude loads it when a task matches.

| Skill | Task |
|---|---|
| [`creator-poster-design`](creator-poster-design/SKILL.md) | The *what*: three style families, typography rules, contrast values measured from 14 references, composition, analysis checklist and quality check before handover |
| [`comfyui-image-generation`](comfyui-image-generation/SKILL.md) | AI base images in a local ComfyUI instance: licence check before choosing a model, settings per model, prompt structure, inpainting instead of regenerating, upscaling, rules for a shared instance |
| [`canva-production`](canva-production/SKILL.md) | The *how* in Canva: formats, building through the Canva connector, typography limits, export for Instagram and print, licence pitfalls |

The skills point to notes in the [vault](../vault/) for background knowledge instead of containing everything themselves. That keeps them short (context cost) and keeps the knowledge maintainable in one place.
