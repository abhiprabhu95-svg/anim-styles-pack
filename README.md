# Anim Styles

37 animation and mixed-media looks for Seedance 2.5 multi-reference video, each locked by a written card and anchor reference images, with one workflow from pitch to prompt.

Each style is one card: an image prompt for an empty environment in the medium, an image prompt for a
character in the medium, a short Style block that carries only how the medium moves, camera defaults, a sound
bed and locks. Each card carries anchor images in `refs/<ID>/` that hold the look in pictures: an empty
plate, a character sheet and a texture sheet (six close-up swatches of the medium's surfaces, attached to
every generation as a content-free surface lock). Each card also has a theory entry in `reference/dna/`:
where the look comes from, its line, shape, colour, light, surface, motion and camera, its three tells and
what breaks it. One workflow covers every style: pick, pitch,
references, direction pass, one prompt, review.

## Install (Claude Code)

```
/plugin marketplace add abhiprabhu95-svg/anim-styles-pack
/plugin install anim-styles@anim-styles
```

Then ask for a style by name or type `/anim-styles`. The bundled `sd25-abhi` skill writes the final Seedance
prompt.

## Install (claude.ai)

Upload `anim-styles-skill.zip` under Settings, Capabilities, Skills.

## What you need

- A Seedance 2.5 host with multi-reference (omni) generation.
- An image model for the references (the cards were written for Nano Banana).
- Python with Pillow, only for `scripts/refs.py` (adds anchors and rebuilds the gallery).

## What is inside

- `skills/anim-styles/SKILL.md`: the workflow and the style table.
- `skills/anim-styles/styles/`: the cards, in four families (cel and 2D, built, living media, 3D and hybrid).
- `skills/anim-styles/refs/`: plate, character sheet and texture sheet per card, a gallery sheet per family,
  and `picker.html`, a page to browse, search and pick a style (open it in any browser).
- `skills/anim-styles/reference/dna/`: what defines each style and what breaks it.
- `skills/anim-styles/reference/`: direction craft, motion signatures, research notes, a blank test log.
- `skills/anim-styles/template/prompt.md`: the prompt template with a worked example.
- `skills/sd25-abhi/`: the Seedance 2.5 prompt system.

## Status

37 cards. Anchor images ship for 37: A1, A2, A3, A4, A5, A6, A7, A8, A9, A10, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8, C9, C10, C11, C12, D1, D2, D3, D4, D5, D6, D7, D8, D9.

Cards without anchors work from text; the skill explains how to make and add them.

## Credits

Card research began from Atomic Gains' "Animation Style Prompts Vol 1" and tapewarp's "Top 8 Seedance
Animation Styles"; the cards here are rewritten for a reference-led workflow. The photoreal toon wildlife card
was reverse-engineered from a public clip by @john_my07.
