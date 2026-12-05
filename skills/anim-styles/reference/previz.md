# Optional: Blender previz (3D blockout as a video guide)

A previz is a plain 3D blockout, animated and recorded as a short video, that goes into the generation as
`@video1`. It takes the camera away from the model: the blockout fixes path, speed, layout and timing; the
sheets, plate and texture sheet fix the look; the Style block fixes how the medium moves.

It is never required. Most shots hold with references, the angle grid and the storyboard. Use it for the
shots that words cannot pin down.

Method adapted from @fotowaala's colour-block previz breakdown ("Fear of Missing Out").

## 1. Ask once, at the direction pass

After the shot plan and before the storyboard, score every shot (section 2), then ask the person one
question. Recommend from the score; never build a blockout unasked.

```
Blender previz (optional). A simple 3D blockout can lock camera path and timing for a shot.
My read: <"no shot here needs it" | "shots 3 and 7 would hold better with one: <reason in a line>">.
If skipped: <"nothing lost" | "expect more takes on those shots">.

1. Skip it: references and storyboard only   <- recommended when no shot scores 2 or more
2. Yes, build the blockout for the flagged shots   (needs Blender connected)
3. Give me the blockout spec and I'll build or record it myself
4. Previz the whole piece as one continuous take
```

Put the recommended option first. If the person says skip, do not raise it again for this piece unless a
shot has failed three takes; then offer it once more for that shot only.

## 2. Does a shot need it? Score it

One point for each that is true:

1. The camera must follow a subject along an exact path, or hit an exact angle while moving.
2. Three or more things must happen in a fixed order at fixed places.
3. Distances or gaps must be exact or stay the same across shots (a jump between two roofs).
4. Something huge and something small share the frame and the size relation matters.
5. Four or more characters move at once, or several share one design and one must be singled out.
6. A vehicle or object does a physical stunt in space (tilts through a gap, launches, lands on something).
7. The same geography is seen from three or more angles in the sequence.
8. You expect 15 or more attempts to get the motion from words alone.

| Score | Verdict | Means |
|---|---|---|
| 0 | PROMPT | Sheets, plate, texture sheet and the written prompt are enough |
| 1 | FRAME | Add a still that fixes composition: a first frame, a frame grab from an earlier take, a placement drawing or a scale sheet. Points 1 and 8 go straight to BLENDER |
| 2 or more | BLENDER | Build a blockout and use it as `@video1` |

Stay with PROMPT for one or two characters acting in place, dialogue, reaction gags on a locked camera,
inserts, a walk and stop, an establishing view, a simple push-in or orbit.

Style fit: previz helps most on cards with a live camera (A2, A3, D1, D2, D8, D9 and the live-action side
of D3 to D6). Cards with a locked or stepped camera (A5, B3, B5, C6, C9) rarely need it; a first frame does
the same job. On family C "risky" cards the medium is the motion, so keep the blockout to camera only and
leave figures as the barest shapes.

## 3. Build the blockout

- **Fewest shapes that explain the action.** Boxes for buildings, capsules for characters. A detailed
  stand-in makes the model keep the stand-in; a plain block lets the sheet supply the design.
- **No textures. One flat colour per subject.** Colour is the contract: the prompt names each colour and the
  reference it becomes. Give each character its identity colour from its sheet; give anything else a colour
  that does not occur elsewhere in the scene.
- **If it must exist in the shot, it gets a block.** A prop that changes hands, a door that opens.
- **Size blocks to the real subject.** The blockout's footprint dictates the silhouette.
- **Flat simple colours for ground, walls and green areas** so the layout reads.
- **Camera is one continuous path** with a smooth speed curve: it slows at beats and stops only for the
  final hold. Fly it like a drone pilot. Use sweeps and arcs; whip pans and rolls break in generation.
- **No handheld noise.** The model amplifies any shake it sees. Add shake in the edit if wanted.
- **Pull the camera back until the whole action is visible.** This fixes more shots than any wording.
- **Lock the lens** and state the same lens in the prompt (family D) or the same shot size (animated cards).
- **Light direction:** put the sun or key where the piece's light comes from.
- **Length:** at least 4 s, at the project's aspect and fps. Generate about twice the slot with a held settle
  at the end when the shot will be trimmed in the edit.
- **Lock the ending.** The last second or two fully locked off, so the payoff plays in stillness.
- If a location's layout matters, build it as boxes first, save the camera view, and generate the plate or
  angle grid from that view so plate and blockout agree.

Working loop: after the first recording, change the live Blender scene only and let the person scrub it
there. Record the final playblast only when they say it is locked.

Two things come out of this step:

1. **Colour key:** block colour | becomes | reference slot.
2. **Camera timeline:** time range | camera | what happens. Read the times from the actual keyframes.

If Blender is not connected, or the person chose option 3, deliver the spec instead: the shape list with
colours, the camera path in a sentence per beat, length, aspect, light direction. A phone video of toys on
a table, or a screen recording from any 3D tool, works as `@video1` if it follows the same rules.

## 4. Use it in the prompt

Attach order with a previz: `@video1` blockout, then the usual images (character sheets, location, texture
sheet, storyboard last). The storyboard is optional on a previz shot; drop it first if slots are short.

Scope line:

```
@video1 = BLOCKOUT | controls: camera path, speed, framing, where each figure and object is, and timing | an untextured guide: its flat colours, plain shapes and smooth surfaces stay out of the shot
```

Then map every block, one sentence each:

```
In @video1 the orange capsule is MIRA (@image1). The grey boxes are the rooftops of @image3. The small
yellow box is the parcel (@image2). The green plane is open sky; it holds nothing.
```

Rules for the prompt:

- **Every block is mapped or said to be nothing.** An unmapped block gets invented into an object.
- **Timeline times are copied from the blockout's keyframes.** If the prompt clock and the video clock
  disagree, the model picks one at random.
- **The blockout owns the camera; the Style block still owns the pose rate.** Add: "The camera follows
  @video1 exactly. Characters move in the style's own timing (<on twos / held poses then bursts / ...>),
  not the smooth glide of the guide." Without this a stepped style comes out fluid.
- **Surfaces still come from the texture sheet.** Keep "Every surface in every shot is rendered as on
  @imageN."
- **Positive phrasing only**, as everywhere in this skill. "The bonnet is bare", never "no mascot".
- Say what comes from where in one line near the top: camera, route, size and timing from `@video1`; design
  from the sheets; place from the location; surface from the texture sheet; motion feel from the Style block.
- The model follows the path more reliably than the frame count. Final timing is set in the edit.

## 5. Check the result

Put the take beside the playblast at the same times. Check in this order: camera path, where each figure
is at each beat, sizes, then look. If the look carries flat guide colours or smooth plastic surfaces, the
scope line or a block mapping is missing. If the camera drifted, simplify the stand-ins before rewording.

Log the first previz shot of any card in `reference/test-log.md`: what the blockout fixed, what it did not.

## 6. Reusing a blockout

One blockout can serve several styles or casts. Keep the video; redo the colour key (remap, void or keep
each block); check each new subject fits its block's size and can do its block's actions; rebuild only the
sheets that change.
