# From a clip you like to a style card

Use this when someone shows a video and says "I want this look". The output is a normal card with anchors,
so the look can be reused on any story with references instead of being re-rolled from text each time.

Worked example: card D6 Photoreal Toon Wildlife was made this way from one 30 s public clip.

## 1. Study the clip, do not guess

- Pull about 20 evenly spaced frames, plus one frame after every cut, into a contact sheet:
  `ffmpeg -i clip.mp4 -vf "fps=20/<seconds>,scale=480:-1,tile=5x4" sheet.jpg`
- Note length, aspect, number of shots and the average shot length.
- If the post shares its prompt, read it, then mark which lines the render obeyed and which it ignored. Only
  the obeyed lines are evidence. In the D6 source the prompt asked for a dynamic camera; the render gave
  locked wides, and the locked wides were the look.
- Listen to the audio if you have the file. If you only have frames, write "audio not checked" on the card.
- Write two lists from what you see: **HELD** (what stayed consistent across shots) and **BROKE** (where it
  fell apart). HELD is what the model can do from this style; BROKE tells you what the card must pin down.

## 2. Find the contrast

Most looks worth copying are a clash of two things. Name both halves in a sentence each:

- **What makes it look real** (or: like the physical medium): light, shadows, lens, focus, surface detail,
  physics, the location.
- **What makes it look animated** (or: designed): proportions, faces, pose timing, gag structure, camera
  rules, anything stylised.

For D6: real fur, hard sun, dust and documentary wides against oversized eyes, acting brows and slapstick
timing. The look lives in the gap, so both halves are written firmly on the card. A card that only describes
one half drifts to plain realism or plain cartoon.

A pure look (all cel, all clay) has no clash; then write what the medium is and how it is filmed instead.

## 3. Sort what you saw into the card's slots

| You observed | Goes to |
|---|---|
| Surface, material, line, colour, light | Plate prompt, Sheet phrase, texture sheet |
| How figures move: pose rate, holds, timing, physics | Style block |
| Shot sizes, lens, moves or locked frames, cut rhythm | Camera defaults |
| Film or tape artefacts | Plate, or post |
| Sound | SFX bed |

Then, as for any card (SKILL.md section 6): flip every "avoid" into the positive thing it protects, and
replace titles, studios and character names with the era and the technique. Credit the source clip in the
card and keep its link out of prompts.

## 4. Write the three tells and what breaks it

For the DNA entry (`reference/dna/<family>.md`):

- **Three tells:** the three things a viewer would point at to name the look.
- **What breaks it:** the nearest wrong versions. Take these from BROKE and from the two halves in step 2
  (for D6: plush smooth CG fur, or an ordinary real animal with no caricature).

If you cannot name three tells, study more frames before writing anything.

## 5. Build the anchors and push the stylised half

Make plate, sheet and texture sheet as in SKILL.md section 9, on the standard subject.

- **Plate:** if the look sits in the real world, write it as a real photograph (camera, lens, aperture, time
  of day), or use a real photo. Pick a place the model knows well.
- **Sheet:** image models fall back to the realistic half. The first D6 sheets came back as near-real
  animals. State the stylisation as measurements ("head about a third larger, eyes about twice real size"),
  name the hybrid in plain words ("a caricatured cartoon character rendered with completely real fur"), and
  choose an expression that shows the design (wide eyes, not half-lidded).
- Once one character lands, attach it when making the next: "same level of caricature as the approved sheet".
- Too far the other way also fails: extreme proportions with no earlier sheet attached turned plush and lost
  the real half. Aim for a moderate push.
- Compare each anchor against the clip's frames side by side before accepting it.

## 6. Prove it on a different story

Run one short test with a new subject and place, not the clip's own story. If it only works on the original
scene, the card has copied content, not style. Log it in `reference/test-log.md`: the source study (HELD and
BROKE), then the test. Fold fixes into the card and mark it tested.

Keep a storyboard rough when testing a hybrid look: a clean cartoon drawing in the board can leak into a
photoreal render as flat drawn frames.
