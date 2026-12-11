---
name: anim-styles
description: 'Anim Styles: one workflow and a library of 38 animation and mixed-media looks for Seedance 2.5 multi-reference (omni) video, each locked two ways: a written card and anchor reference images. Covers cel and 2D (storybook feature, 80s anime, slapstick, rubber hose, sitcom, lo-fi sunset, deadpan flat), built and stop-motion (clay, felt, paper, papier-mache, marionette, tokusatsu), living media (ink, silk, paint-on-glass, charcoal, gouache, webtoon, embroidery, screen print, CRT), and 3D and hybrid (painterly, feature, comic, puppet film, retro game, sketchy 3D, Spyderverse animation (comic-print 3D), toon in live action, photoreal toon wildlife). Use when the user invokes /anim-styles, names one of these looks for an AI video, asks what animation styles are available, or wants a text-to-video style prompt turned into a reference-led one.'
user-invocable: true
---

# Anim Styles

**The law:** references carry the surface, text carries how it moves. A still can show ink line, palette, clay
and paper fibre. A still cannot show "on twos", a held pose, a smear drawing, pendulum lag or stitches
rearranging. So every style is locked three ways: **anchor images** (plate, character sheet, texture sheet)
hold the surface, the card's **Style block** holds only motion, camera and sound, and the card's **DNA**
(`reference/dna/`) says why it reads as that style, so you know what to protect when a result drifts.

**Three clocks.** Every medium is defined by how often the pose changes (pose rate), how often the surface
changes (surface rate: every frame, only where touched, or never) and how the camera may move (camera rate:
locked, stepped or live). A faithful style gets all three right; a fake lays a texture over motion the
material could never make. Table for every type: `reference/motion-signatures.md`.

## 0. The workflow (same for every style)

1. **Pick** the style: table in section 1, pictures in `refs/gallery.jpg`. Then read that card's DNA entry
   in `reference/dna/<family>.md` (cel, built, medium, hybrid) before writing anything: where the look comes
   from, its line, shape, colour, light, surface, motion and camera, its three tells and what breaks it.
2. **Pitch** setting, cast and a beat list. Wait for an OK before making anything.
3. **References** (section 2): attach the card's anchors to the image model and make this project's own
   character sheets and look plate in that medium. The card's texture sheet goes into the video generation
   as its own reference.
4. **Direction pass** (section 3): rule card, geography, shot plan, angle grid, state ledger, storyboard.
   Once per piece, after the shot plan, ask the optional Blender previz question (`reference/previz.md`).
5. **One prompt** (section 4): the card's Style block, camera defaults, SFX bed and locks, assembled with the
   template into one multi-reference generation with timed cuts.
6. **Generate, review, log** (section 8). The person generates on their Seedance 2.5 host unless they ask
   otherwise; ask before spending anyone's credits.

House defaults: no music bed in the generation (SFX and voice only; music goes on in the edit), one
high-quality master, and a different look for each piece in a series.

The prompt itself is written with the bundled **sd25-abhi** skill (lowercase `@image` tags, a timestamped
timeline, positive phrasing only, under 10,000 characters). This skill supplies the 【Style】 block, camera
defaults, SFX bed and 【Locks】; sd25-abhi governs everything else. Animated cards skip 【Camera Spec】; family D
hybrids keep it for the live-action side.

**Quick mode** (a 4 to 6 s test, one or two shots): attach the card's anchor plate as the only style image,
then write: the Style block, one sentence of place and light, one sentence per character, the shots with
rough seconds, the SFX bed, "No music". Good for trying a look before the full workflow.

## 1. Pick the style

Status: **tested** = a real piece was made and approved; **look ok** = a pilot confirmed the look; blank =
untested in omni. Anchors: which images ship in `refs/<ID>/`.

| ID | Style | Card file | Ref fit | Status |
|---|---|---|---|---|
| A1 | Storybook Feature (late-1930s painted cel) | styles/cel.md | high | |
| A2 | 80s Anime Cel (+ Fantasy OVA, Sci-Fi OVA variants) | styles/cel.md | high | look ok |
| A3 | Creature-Adventure TV Anime | styles/cel.md | high | |
| A4 | Golden-Age Slapstick | styles/cel.md | high | look ok |
| A5 | Rubber Hose B&W | styles/cel.md | high | |
| A6 | Prime-Time Sitcom | styles/cel.md | high | |
| A7 | Comedic Noir Cartoon | styles/cel.md | high | |
| A8 | Mid-Century Editorial 2D | styles/cel.md | high | |
| A9 | Lo-Fi Sunset 2D | styles/cel.md | high | |
| A10 | Deadpan Flat | styles/cel.md | high | tested |
| M1 | Smear module (adds to any A card) | styles/cel.md | n/a | |
| B1 | Claymation (+ daylight garden variant) | styles/built.md | highest | |
| B2 | Needle-Felt Wool | styles/built.md | highest | |
| B3 | Paper Cut-Out | styles/built.md | highest | |
| B4 | Papier-Mache | styles/built.md | highest | |
| B5 | Marionette Theatre | styles/built.md | highest | |
| B6 | Tokusatsu Suitmation | styles/built.md | high | |
| C1 | Sumi-e Ink | styles/medium.md | risky | |
| C2 | Painted Silk | styles/medium.md | risky | |
| C3 | Paint-on-Glass | styles/medium.md | risky | |
| C4 | Charcoal Noir | styles/medium.md | medium | |
| C5 | Marker Doodle | styles/medium.md | medium | |
| C6 | Illuminated Manuscript | styles/medium.md | medium | |
| C7 | Embroidery Tapestry | styles/medium.md | risky | |
| C8 | Marbled Paper | styles/medium.md | risky | |
| C9 | Screen-Print Poster | styles/medium.md | medium | |
| C10 | RGB Phosphor CRT | styles/medium.md | medium | |
| C11 | Storybook Gouache | styles/medium.md | high | |
| C12 | Glow Webtoon | styles/medium.md | high | |
| D1 | Painterly 3D (+ Comic 3D variant) | styles/hybrid.md | high | |
| D2 | Feature 3D (+ Clay-hair 3D Cartoon variant) | styles/hybrid.md | high | |
| D3 | Toon in Live Action | styles/hybrid.md | high | |
| D4 | Creature VFX in Live Action | styles/hybrid.md | high | |
| D5 | Living Action Figures | styles/hybrid.md | highest | |
| D6 | Photoreal Toon Wildlife (live-action-remake slapstick) | styles/hybrid.md | high | tested |
| D7 | Puppet Film | styles/hybrid.md | high | |
| D8 | Retro Game 3D (PS1 low-poly, PS2 cutscene variant) | styles/hybrid.md | high | tested |
| D9 | Sketchy 3D | styles/hybrid.md | high | tested |
| D10 | Spyderverse Animation: comic-print 3D (+ Dark Mirror, Watercolour, Ink Blot, Home Movie, Neon Grid, Pop Burst, Glitch variants) | styles/hybrid.md | high | |

"Risky" = the medium itself is the motion (ink dissolving, pigment flowing, thread restitching). A still plate
can freeze that into a mapped texture. On those cards the plate is scoped to the bare surface only, and the
first test is an A/B: plate attached vs no plate.

**When the person has not named a style** (or says "show me the styles"), never make them recall names:

- If they described a look in plain words, match it against `refs/styles.json` (one plain line per style)
  and offer the two or three closest, each with its line and its row cut from the family sheet.
- Otherwise show pictures, one family at a time so nothing is small: `refs/gallery_A.jpg` (cel and 2D),
  `gallery_B.jpg` (built), `gallery_C.jpg` (living media), `gallery_D.jpg` (3D and hybrid). Each row is
  plate, character, textures, shown whole. Ask which family first if they have no idea at all.
- For browsing on their own, open `refs/picker.html`: search by description, filter by family, click an
  image to enlarge, and "Use this style" copies `/anim-styles <ID> <name>:` ready to paste with the idea.
- Accept an ID, a name, a description or "the clay one" as the answer.

`python scripts/refs.py gallery` rebuilds the sheets and the picker after any anchor changes.

Read only the card file you need. Every card has the same fields: **Plate** (image prompt for an empty
environment in the medium), **Sheet** (image prompt for a character in the medium), **Style** (goes into the
video prompt verbatim), **Camera**, **SFX bed**, **Locks**, a **Test episode**, sometimes **Variants**.

## 2. References

### Anchors: the look, locked in pictures

`refs/<ID>/` holds the card's anchor images: `plate.jpg` (empty environment), `sheet.jpg` (a character in
the medium), `texture.jpg` (six close-up swatches of the medium's surfaces), sometimes `sheet2.jpg` and
`frame.jpg` (a finished frame with the character in the world).
`refs/gallery.jpg` shows them all; `python scripts/refs.py status` lists which cards have them.

Use them in this order:

1. **To make this project's references.** Attach the card's anchors to the image model next to the card's
   Plate or Sheet prompt and add: "Match the reference images' medium, line, palette and surface exactly.
   Copy the style, not their characters, objects or composition." This is what keeps a new project on the
   same look as the last one.
2. **As a stand-in look plate** for a quick test: the anchor plate goes in the last slot with the LOOK PLATE
   scope line below.
3. **To check a result.** Put a frame of the output beside the anchor; if line weight, palette or surface
   differ, fix the references before touching the prompt.

Anchors bleed content (a pose, a prop, a face can reappear). Once two or three frames of a project are
approved, use those as the style references for the rest of that project.

A card with no anchors yet works from its text alone; make its anchors on first use (section 9) so the next
project starts from pictures.

### Texture sheet: the surface lock (16:9, 2k)

`refs/<ID>/texture.jpg` is six swatches in a 3 x 2 grid: skin or main surface, hair or fur, cloth, a hard
surface, sky or distance, and the style's signature mark shown large. It holds no character and no place, so
it is the one style reference that cannot leak content. That makes it safe to attach to every generation.
It can still leak light: the swatches of materials (skin, hair, cloth, hard surface) are lit by one neutral
warm-white key, so each shows its own colour. A coloured rim baked into a swatch rides into every shot on every
angle, as on a character sheet. Only a swatch whose colour comes from its own lights (a neon skyline) keeps that
colour.

- **In the video generation:** attach it after the look plate and before the storyboard, with this scope line:
  ```
  @imageN = TEXTURE SHEET | controls: how skin, hair, cloth, hard surfaces and sky are rendered, plus line and grain | a swatch chart only: its grid, gaps and close-up framing stay out of the shot
  ```
  and one sentence in the Style block: "Every surface in every shot is rendered as on @imageN."
- **In the image model:** attach it with the plate and sheet anchors when making a project's own references.
- **When slots are short** (many characters): keep the texture sheet and drop the look plate before dropping
  a character. The plate's job is covered by the angle grid; nothing else covers the texture sheet.
- **A project with its own palette or materials** (a blue fox, a neon city): regenerate the sheet for the
  project with the card's six swatch lines from its DNA entry, swapping in the project's colours, and attach
  the card's texture sheet as the style reference.
- **To check a result:** crop skin, hair, cloth and a wall from an output frame and put them beside the
  swatches. A mismatch names the surface to fix in the next prompt.

### Look plate (project aspect, 2k or higher)

An empty environment made in the medium: the card's Plate prompt with the place filled in. Always "full-bleed
frame filling the entire image edge to edge" and "the scene is empty of characters". Scope line:

```
@imageN = LOOK PLATE | controls: medium, palette, surface texture and background rendering only | its composition and camera angle are free
```

### Character sheet (16:9, 2k or higher)

Made **in the medium** (a clay puppet, an inked cel drawing, a felt doll), never a photo of a person on grey.
Use the card's Sheet phrase. Pattern: "Character turnaround: the same <character> shown three times side by
side on one continuous flat <ground> that runs edge to edge. Left: full body, front. Middle: full body,
three-quarter. Right: head and shoulders. The image holds only the character and the plain ground, with clean
empty margins." Scope line:

```
@image1 = <NAME> | controls: design, proportions, colours and material | the plain ground and side-by-side layout stay out of the shot
```

Light the sheet flat and neutral (soft white light, no coloured key or rim gels), whatever the card's scene
light is. Coloured light baked into a sheet becomes part of the character and follows them into every shot,
on the same side of the frame, whatever the scene's sources are. The scene light lives in the plate and the
prompt.

Image-model traps: never write "sheet", "model sheet", "contact sheet", "costume test" or "film strip" in the
image prompt (it adds labels and borders that the video model copies). Inspect every image and crop stray text
or margins before attaching. Props that recur get their own turnaround. All characters are original designs;
the cards name eras and techniques, never properties.

**Hybrids (D3 to D7):** two domains. Live-action side = a real location photo or photoreal plate + 【Camera
Spec】. Character side = a sheet in its own medium. Say which reference owns which domain.

**Attach order:** `@image1` hero sheet, up to four character or prop sheets, then the location (plate or
angle grid), then the texture sheet, storyboard last.

## 3. Direction pass (required for every full piece)

Read `reference/direction.md` first: it holds the craft (staging, timing, continuity, cutting, state,
storyboarding) this pass applies. Method: tight prompting + a rough blockout storyboard + a labelled
multi-angle location grid, all inside one multi-reference generation. Do this between the approved beat list
and the prompt.

1. **Rule card.** One location, a closed prop list (count each prop), who can affect whom, what never happens.
2. **Geography sentence.** One camera side for the whole piece, each character's screen side, and every
   character and prop pinned to a stable anchor ("the shopkeeper always stands behind the counter; the milk
   can is at the counter's left end").
3. **Shot plan.** One action and one acting character per cut; 3 to 5 cuts for 15 s as the default, up to 8
   when each is a single simple event. Establish the whole space in cut 1 or 2. Two or three camera setups,
   reused. Never cut between a cause and its effect; put the reaction in the same shot when it fits.
   Back-to-back shots differ by a full shot size. Gag shape: setup held, fast action, held result, one
   reaction, out on the laugh.
4. **Location angle grid (replaces the single plate).** One image, 2x2 or 3x2, the same set from each camera
   setup, every panel labelled with a letter and plain name (`A WIDE FRONT`, `B MID COUNTER`). Generate it from
   the master plate as a reference, at 4K so each panel keeps detail, and ship a JPG under about 3 MB. Include
   an establishing view and one angle well off it. Scope: `controls: the set's layout, props, palette and
   painting style from each named angle | labels and gutters stay out of the shot`. Every segment names its
   angle. If a set drifts across cuts, split the grid into separate images.
5. **State ledger.** One row per cut: angle | start state of every character and prop (anchor, facing, hands
   full or empty) | the ONE event | end state. Row N+1 starts where row N ended. Each prop has exactly one
   owner or one resting place per row. A change of place, owner or state gets its own row, on screen.
6. **Rough blockout storyboard.** One image, a clean pencil thumbnail grid of 15 panels or fewer, read left to
   right, top to bottom, characters as rough colour-coded shapes.
   - **Nothing but picture inside a panel:** no arrows, numbers, letters, labels, speed lines, impact stars,
     ghost poses or insets. Thin gutters only. Order and angle are stated in the prompt.
   - **Motion is shown by panels:** a hold or reaction = 1 panel; a simple move = 2 (start, end); an action
     with a wind-up and a contact = 3 (start, contact, end), all on the identical background.
   - **One instance of each prop per panel,** drawn where the ledger says it is at that moment. A pick-up or
     hand-off = 3 panels on one unchanged framing: prop at rest with the taker's hand or beak empty; prop at the
     moment of contact; prop with its new owner and the resting place visibly empty. A panel for the START of a
     cut never shows the prop already taken.
   - Generate with the sheets and master plate attached. Check it against the geography sentence first, then
     hook-ups (last panel of a cut matches the first panel of the next).
   - Scope: `controls: shot order, framing and where each character and prop sits at each moment | its pencil
     style and gutters stay out of the render; the finished look comes from the sheets and the location grid`.
     In the timeline write `PANELS 4-6` per segment and say what each panel is ("panel 4 start, 5 contact, 6 end").
7. **Hook-ups in the prompt.** Each segment: carried state as a clause (including empty hands and where the
   prop rests), then the event in order expression, body move, settle, then the end state. Restate screen side
   and facing. Write absence as a visible state ("the brass plate is empty").
8. **Recurring props** get their own reference image, unheld, separate from the character sheets.
9. The person approves ledger + storyboard before any video credits are spent. Cut times are budgets; final
   timing is set in the edit.

### Optional: Blender previz

A plain 3D blockout recorded as a short video and attached as `@video1` locks camera path, layout and
timing for shots that words cannot pin down. It is never required. After the shot plan, score each shot
and ask the person once, with your recommendation first: skip it, build the blockout for the flagged
shots, hand over a blockout spec, or previz the whole piece. The score, the question to ask, the blockout
rules, the `@video1` scope line and how the prompt changes are all in `reference/previz.md`. Read it only
when the person says yes or a shot scores 2 or more.

If a shot still fails without one: first a first and last frame for that shot, then offer the blockout
again for that shot only.

## 4. Assemble the prompt

Template and a worked example: `template/prompt.md`. From the card:

- 【Style】 ← the card's Style block, verbatim. Add M1 when fast action needs smears.
- 【Timeline】 ← camera defaults shape the shot and camera fields; hold-then-burst timing goes in the action
  field ("holds the pose 1 s, then snaps").
- 【Audio】 ← the card's SFX bed + `(no music)`.
- 【Locks】 ← the card's locks + identity and prop locks.

Do not re-describe design, palette or texture that the sheets and plate already show. The Style block is 400
to 900 characters so a 30 s, 14-cut timeline still fits under 10k.

## 5. Lessons from tests (fold into every prompt)

The sheet + plate + slim Style block has held the look, the character model and stepped timing in every
pilot; what failed was shot writing, not style.

- **Restate time of day, light and weather inside every timeline segment.** A cut that does not mention them
  comes out flat-lit and dry, even with 【Look】 and the plate saying night and rain.
- **Give every close-up a written background.** Left blank, the model invents one (it put a train interior
  behind a character standing on the platform).
- **Travelling shots: name what slides through frame and in which direction** (floor, columns, the vehicle),
  plus one foreground object that crosses the subject. "Camera tracks at 18 km/h" alone gives a treadmill.
- **Keep wide low angles away from large vehicles and walls.** 84° beside a train warped the carriage; use 47°.
- **Time impact frames and smears in seconds** (0.1 s, 0.15 s). "Two frames" was held for half a second.
- **Lock object state across cuts** (doors open, train moving) in 【Scene】, each segment and 【Locks】.
- **A plate's vehicle or prop design carries over**; say so in its scope line if you want it to.
- **Say where eyes go** ("eyes stay on each other or on the action") in any style where a look to the lens
  breaks the scene.
- **A machine or gag prop gets its cause and effect written out** (what is hit, what moves, in what order),
  and the framing must hold every part of it.
- When one or two cuts fail in a good take, write a short insert for those cuts and splice; keep the rest.

## 6. Translating a new text-to-video style prompt into a card

1. Sort every sentence into: surface / motion grammar / camera grammar / capture artefacts / audio.
2. Surface + artefacts → Plate prompt and Sheet phrase. Motion → Style block. Camera → defaults. Audio → SFX bed.
3. Flip each "avoid / must not appear" into the positive target it protects ("no stringless movement" →
   "every limb hangs from a visible string"). Drop ones the references already settle.
4. Remove film titles, studio and character names, and filler (premium, lavish, beautiful, cinematic).
5. Replace music cues with the rhythm they implied, carried by SFX.
6. Keep the source story as a test episode, add the card to the table as untested, and make its anchors.

**From a clip instead of a prompt.** When the person shows a video and wants that look, read
`reference/clip-to-card.md`: study frames (what held, what broke), name the two halves of the look (what makes
it real, what makes it animated), sort into the same slots, write three tells and what breaks it, build
anchors with the stylised half pushed, then prove the card on a different story.

## 7. Post (optional, ffmpeg)

- **Stepped timing that will not prompt in:** `-vf "fps=12,fps=24"` forces true twos (use 8 for threes). Apply to
  character-heavy shots only if the generation came out too fluid. Never on B5 (marionettes are filmed live).
- Capture artefacts (gate weave, nitrate scratches, VHS, CRT scanlines) are added here when the plate did not
  carry them, never as a generic grain overlay.
- 4:3 crop for A1, A4, A5, B6 when the piece is posted as an archive-style reel.

## 8. Test and log

For a first test of a card: text-only vs sheet + plate + slim block, same story, lowest resolution. Append to
`reference/test-log.md`: date, card, refs used, what held, what broke, the fix. Then fold the fix into the
card, update the Status cell in section 1, and save the best plate, sheet and frame as that card's anchors.

## 9. Adding or updating a card and its anchors

1. Write the card in the right family file with the standard fields (section 6 for a translated one,
   `reference/clip-to-card.md` for one taken from a clip).
2. Add its row to the table in section 1.
3. Make the anchors with the card's own Plate and Sheet prompts. For an untested card use a plain standard
   subject so the gallery compares like with like: place = "a small street-corner cafe with one table and a
   parked bicycle"; character = "a courier in a red jacket with a canvas satchel". Family C plates stay bare
   surfaces as their cards say.
   Then write the card's DNA entry in `reference/dna/<family>.md` (same fields as the others, ending in six
   swatch lines) and make the texture sheet with the plate and sheet attached: "A style texture sheet in
   exactly the same medium, line and finish as the attached images (copy their style, not their content): six
   equal rectangular swatches in a tidy grid, three across and two down, separated by thin even gaps of plain
   grey, the grid filling the whole frame. Each swatch is an extreme close-up material study filling its
   rectangle. Top row, left to right: <1>; <2>; <3>. Bottom row, left to right: <4>; <5>; <6>. The sheet shows
   surfaces only."
4. Check each image: on medium, full-bleed, no lettering or borders, nothing recognisable from an existing
   property. Then:
   ```
   python scripts/refs.py add <ID> plate <image>
   python scripts/refs.py add <ID> sheet <image>
   python scripts/refs.py add <ID> texture <image>
   python scripts/refs.py gallery
   ```
   Roles: `plate`, `sheet`, `sheet2`, `frame`, `texture`. Images are saved as JPEG, 2560 px on the long side.
5. After a real project in that style, replace the standard-subject anchors with the approved ones.
