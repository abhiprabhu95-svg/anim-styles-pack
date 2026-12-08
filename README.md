# Anim Styles

**37 animation looks for AI video, each one locked so it comes out the same every time.**

A Claude skill for Seedance 2.5 multi-reference video. Name a style and an idea; it takes you from pitch to a ready-to-paste prompt, with reference images that hold the look.

![Twelve of the 37 styles, same street-corner cafe in each](assets/hero.jpg)

*The same street-corner cafe in twelve of the styles.*

## Contents

- [Why it holds a look](#why-it-holds-a-look)
- [The styles](#the-styles)
- [How a piece gets made](#how-a-piece-gets-made)
- [Picking a style](#picking-a-style)
- [Install](#install)
- [What you need](#what-you-need)
- [What is inside](#what-is-inside)
- [Add your own style](#add-your-own-style)
- [Credits](#credits)

## Why it holds a look

Text prompts drift. A reference image can show ink line, palette, clay and paper fibre, but it cannot show timing. So each style is locked three ways:

| Lock | What it is | What it controls |
|---|---|---|
| **Anchor images** | An empty location, a character turnaround and a texture sheet, all in the style | The surface: line, colour, material |
| **Style card** | A short written block that goes into the prompt | Motion, camera and sound: how often poses change, what the camera may do |
| **Theory entry** | Where the look comes from, its three tells and what breaks it | What to protect when a result drifts |

One style, three anchors (Sketchy 3D):

| Location plate | Character sheet | Texture sheet |
|---|---|---|
| ![plate](skills/anim-styles/refs/D9/plate.jpg) | ![sheet](skills/anim-styles/refs/D9/sheet.jpg) | ![texture](skills/anim-styles/refs/D9/texture.jpg) |

### The texture sheet

Six close-up swatches: skin, hair, cloth, a hard surface, sky, and the style's signature mark. It holds no character and no place, so it is the one style reference that cannot leak content into a shot. That makes it safe to attach to every generation.

| Claymation | 80s Anime Cel | Sumi-e Ink |
|---|---|---|
| ![B1](skills/anim-styles/refs/B1/texture.jpg) | ![A2](skills/anim-styles/refs/A2/texture.jpg) | ![C1](skills/anim-styles/refs/C1/texture.jpg) |

## The styles

Every row below is one style: location, character, textures. All were generated on the same subject (a courier in a red jacket, a street-corner cafe) so the styles compare like with like.

### A. Cel and 2D

Drawn animation: painted cels, TV anime, slapstick shorts, flat modern cartoons.

![Cel and 2D styles](skills/anim-styles/refs/gallery_A.jpg)

| ID | Style | The look |
|---|---|---|
| A1 | **Storybook Feature** | Soft painted fairy-tale cartoon from the late 1930s, watercolour backgrounds, gentle and lush |
| A2 | **80s Anime Cel** | Hand-painted 1980s anime, hard two-tone shadows, film grain, dramatic and moody |
| A3 | **Creature-Adventure TV Anime** | Bright late-90s TV anime, bold outlines, simple colours, kid and creature adventures |
| A4 | **Golden-Age Slapstick** | 1940s chase cartoon, stretchy animals, big takes and wild slapstick gags |
| A5 | **Rubber Hose B&W** | Early-1930s black-and-white cartoon, noodle limbs, pie eyes, bouncy and scratchy |
| A6 | **Prime-Time Sitcom** | Flat prime-time sitcom cartoon, thick even outline, simple colour, talky comedy |
| A7 | **Comedic Noir Cartoon** | Adult TV cartoon played as noir, heavy shadows, dry deadpan comedy |
| A8 | **Mid-Century Editorial 2D** | Mid-century magazine illustration in motion, flat shapes, limited palette, stylish |
| A9 | **Lo-Fi Sunset 2D** | Calm lo-fi 2D, sunset gradients, clean line, quiet everyday moments |
| A10 | **Deadpan Flat** ✓ | Flat cartoon with cobalt shadows and a blank deadpan face, dry what-if comedy |

### B. Built

Stop-motion and practical craft: things made by hand and moved a frame at a time.

![Built styles](skills/anim-styles/refs/gallery_B.jpg)

| ID | Style | The look |
|---|---|---|
| B1 | **Claymation** | Stop-motion clay puppets with thumbprints, on handmade miniature sets |
| B2 | **Needle-Felt Wool** | Stop-motion fuzzy wool felt figures, soft and cosy |
| B3 | **Paper Cut-Out** | Flat paper cut-out puppets on layered paper, jerky and handmade |
| B4 | **Papier-Mache** | Lumpy painted papier-mache puppets, rough newspaper texture, carnival feel |
| B5 | **Marionette Theatre** | Carved wooden string puppets on a small theatre stage |
| B6 | **Tokusatsu Suitmation** | Rubber-suit monsters and robots on miniature cities, old Japanese monster-movie feel |

### C. Living media

The medium itself moves: ink bleeds, paint smears, thread restitches.

![Living media styles](skills/anim-styles/refs/gallery_C.jpg)

| ID | Style | The look |
|---|---|---|
| C1 | **Sumi-e Ink** | Black ink wash on rice paper that bleeds and blooms as things move |
| C2 | **Painted Silk** | Delicate painting on silk, flowing pigment, classical and elegant |
| C3 | **Paint-on-Glass** | Thick wet oil paint pushed around on glass, smeary and dreamlike |
| C4 | **Charcoal Noir** | Smudgy charcoal drawing with erased trails, dark and gritty |
| C5 | **Marker Doodle** | Felt-tip marker doodles on white paper, wobbly and playful |
| C6 | **Illuminated Manuscript** | Medieval manuscript page with gold leaf, figures moving in the margins |
| C7 | **Embroidery Tapestry** | Stitched embroidery on cloth, thread figures that restitch as they move |
| C8 | **Marbled Paper** | Swirling marbled paper shapes, liquid colour patterns |
| C9 | **Screen-Print Poster** | Screen-print poster, two or three flat inks, halftone dots, bold and graphic |
| C10 | **RGB Phosphor CRT** | Glowing dots on an old CRT screen, scanlines and colour fringing |
| C11 | **Storybook Gouache** | Cosy gouache picture-book painting, chalky and warm |
| C12 | **Glow Webtoon** | Soft glowing digital webtoon, pastel light, romantic |

### D. 3D and hybrid

Stylised 3D, and animated characters mixed with real footage.

![3D and hybrid styles](skills/anim-styles/refs/gallery_D.jpg)

| ID | Style | The look |
|---|---|---|
| D1 | **Painterly 3D** | 3D with visible brushstrokes, like a moving painting; also a comic-book variant |
| D2 | **Feature 3D** | Polished big-studio 3D cartoon, big eyes, soft warm light |
| D3 | **Toon in Live Action** | Hand-drawn cartoon characters inside real filmed places |
| D4 | **Creature VFX in Live Action** | A realistic creature or monster in real footage |
| D5 | **Living Action Figures** | Toy action figures come alive in real rooms, plastic joints and all |
| D6 | **Photoreal Toon Wildlife** ✓ | Real-looking animals with cartoon faces doing slapstick, shot like a nature documentary |
| D7 | **Puppet Film** | 3D that looks like handmade puppets filmed on small sets |
| D8 | **Retro Game 3D** ✓ | Chunky low-poly 90s video game graphics; also a smoother PS2 cutscene variant |
| D9 | **Sketchy 3D** ✓ | Matte 3D figures with pencil lines drawn over them, in a painted watercolour world |
| D10 | **Spyderverse Animation** ✓ | 3D characters redrawn as a printed comic: ink lines, halftone dots, colour fringes instead of blur, acting on twos, neon coloured light; each place its own medium |

✓ = a full piece has been made and approved in this style. The rest have confirmed anchors and are untested in a full piece.

## How a piece gets made

1. **Pick** a style by name, ID or description.
2. **Pitch**: setting, cast and a beat list. Nothing is generated until you approve it.
3. **References**: a character sheet per character and an empty location, made in the style using the anchors.
4. **Direction pass**: shot plan, a labelled angle grid of the location, a state ledger and a clean blockout storyboard, so characters and props stay where they should across cuts. Claude also asks once whether you want a Blender previz (optional, see below).
5. **One prompt**: a single Seedance prompt that gives each image its job and adds the style's motion, camera and sound rules.
6. **Review**: the result is checked against the anchors, and what broke is logged back into the card.

Images attach in this order: character sheets, location, texture sheet, storyboard last.

For a quick look test there is a short mode: one anchor image, a 4 to 6 second shot.

### Optional: Blender previz

For shots where the camera path or layout must be exact (a chase along rooftops, a stunt through a gap, a crowd where one figure must stay findable), a plain 3D blockout can be recorded and attached as a video guide. Boxes and capsules in flat colours fix the camera, route, sizes and timing; the reference images still supply the look. Claude scores each shot, tells you which ones would benefit and asks once. You can skip it, have it built in Blender, or get a spec and build it yourself. Details: `skills/anim-styles/reference/previz.md`.

## Picking a style

You never need to remember a name.

- **Describe it**: "grainy paper cut-out", "old video game", "soft watercolour with ink lines". The skill offers the closest matches.
- **Browse the picker**: open [`picker.html`](skills/anim-styles/refs/picker.html) (download it, then double-click). Search by description, filter by family, click any image to enlarge, and "Use this style" copies the command.
- **Say the ID**: `D9`, `B1`, or just "the clay one".

## Install

**Claude Code**

```
/plugin marketplace add abhiprabhu95-svg/anim-styles-pack
/plugin install anim-styles@anim-styles
```

Then type `/anim-styles` with a style and an idea, for example:

```
/anim-styles D9 Sketchy 3D: a courier races a pigeon across the old town, 15 s, 9:16
```

The bundled `sd25-abhi` skill writes the final Seedance prompt.

**claude.ai**: upload `anim-styles-skill.zip` under Settings, Capabilities, Skills.

## What you need

- A Seedance 2.5 host with multi-reference (omni) generation.
- An image model for the references (the cards were written for Nano Banana).
- Python with Pillow, only for `scripts/refs.py` (adds anchors, rebuilds the gallery and picker).

## What is inside

| Path | What |
|---|---|
| `skills/anim-styles/SKILL.md` | The workflow and the style table |
| `skills/anim-styles/styles/` | The 37 cards in four family files |
| `skills/anim-styles/refs/` | Plate, character sheet and texture sheet per style, family gallery sheets, `picker.html` |
| `skills/anim-styles/reference/dna/` | Theory per style: origin, line, shape, colour, light, surface, motion, camera, three tells, what breaks it |
| `skills/anim-styles/reference/` | Direction craft, motion signatures, the optional Blender previz guide, research notes, a blank test log |
| `skills/anim-styles/template/prompt.md` | The prompt template with a worked example |
| `skills/sd25-abhi/` | The Seedance 2.5 prompt system |

38 cards. Anchor images ship for 38: A1, A2, A3, A4, A5, A6, A7, A8, A9, A10, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8, C9, C10, C11, C12, D1, D2, D3, D4, D5, D6, D7, D8, D9, D10.

## Add your own style

Write a card with the standard fields, generate its plate, character sheet and texture sheet on the standard subject, then:

```
python scripts/refs.py add <ID> plate <image>
python scripts/refs.py add <ID> sheet <image>
python scripts/refs.py add <ID> texture <image>
python scripts/refs.py gallery
```

Section 9 of `SKILL.md` has the full steps, including how to turn any text-to-video style prompt into a card.

**Seen a clip with a look you want?** `reference/clip-to-card.md` is the method for reverse-engineering it: study the frames, name what makes it look real and what makes it look animated, write both halves into a card, build the anchors, then prove it on a different story. Card D6 was made this way from one 30-second clip.

## Credits

Card research began from Atomic Gains' "Animation Style Prompts Vol 1" and tapewarp's "Top 8 Seedance Animation Styles"; the cards here are rewritten for a reference-led workflow. The photoreal toon wildlife card was reverse-engineered from a public clip by @john_my07. The optional previz method is adapted from @fotowaala's colour-block previz breakdown. All anchor images are original generations; the cards name eras and techniques, never properties.
