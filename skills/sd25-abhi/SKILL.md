---
name: "sd25-abhi"
description: "Abhishek's Seedance 2.5 prompt system for Higgsfield, Artlist and Machgen, including real-world camera, lens, shutter and film-stock specs for realistic cinematic shots. Use before writing, fixing or critiquing ANY Seedance prompt, or on /sd25-abhi or SD2.5ABHI."
---

# SD2.5ABHI: Seedance 2.5 Prompt System

Turn scripts, scenes and ideas into Seedance 2.5 prompts that are blocked, lit and paced like film. Seedance is literal: it executes what is written and fills every gap with the easiest option. The job is to remove every alternative interpretation.

**Output:**
- One clip → one prompt in a code block, plus a settings line outside it.
- Several prompts (a scene split into clips, a sequence, an episode) → one HTML shotlist (see SHOTLIST OUTPUT), published as an artifact when the Artifact tool is available, otherwise saved as `shotlist.html`.

---

## ABHI'S RULES (always apply, override everything below)

1. **Tags:** lowercase, no space: `@image1`, `@image2`, `@video1`, `@audio1`. Number each media type separately in attach order. Never `@Image 1`, `@Image1` or `@IMAGE1`. If the user has named platform Elements (e.g. `@char_adam_v1`), use those names exactly, identically in every prompt.
2. **Timeline with timestamps in every prompt.** Cuts are the default. A one-take still gets a timeline: its segments are camera and action beats inside one continuous shot. Never deliver a prompt without a `【Timeline】`.
3. **Positive phrasing only. No negative prompts, no "no X" lists, no anti-style lines.** State the target. The only short exceptions: `(no music)` in the audio and "the frame stays clean and text-free" for captions.
4. **Under 10,000 characters per prompt** (Higgsfield, Artlist and Machgen all take it). Size to the beat: an insert or 4–8s action ~600–2,000; a 15s take ~2,000–5,000; a dense 30s scene ~5,000–9,500. Every line must change the result.
5. **Don't re-describe what a reference shows.** Wardrobe, set and prop design come from the reference. Text gives a minimal anchor plus anything new or changed.
6. **Every element in frame moves:** extras, animals, lights, smoke, rain, curtains, props, traffic, water. Nothing sits frozen unless the prompt says it holds still.
7. **Audio brackets:** music `( )`, sound effects `< >`, dialogue `{ }`.
8. **Hindi dialogue:** only the spoken line goes in Devanagari inside `{ }`; the rest of the prompt stays English.
9. **Realism gets a real camera.** Any live-action, photoreal or cinematic shot carries a 【Camera Spec】 block emulating a real camera package (body, lens family, focal lengths in mm with FOV, T-stop, focus distance, shutter angle, frame rate, ISO, filters, rig), and every spec is paired with its visible result. Timeline segments state the lens: `Shot: CU, 85mm (29°), T2, focus 1.2 m`. See CAMERA SPEC and APPENDIX E.

---

## CORE PRINCIPLE: WRITE THE VISIBLE

The model reacts to what can be seen and measured. Test every phrase: **can a camera, light meter or stopwatch measure this?** If not, replace it.

- ❌ "tense scene" → ✅ "he freezes, slowly clenches his fist, light only from the side, half his face in shadow"
- ❌ "cool cinematic shot of a car, epic, fast" → ✅ "low tracking shot alongside the car as it powers through a wet curve at 60 km/h, headlights glowing, spray off the tyres, hard buffeting camera shake"
- ❌ "cinematic lighting" → ✅ "single hard key 45° camera-left, 3200K, deep shadow camera-right"

Delete filler on sight: stunning, breathtaking, epic, cinematic, masterpiece, award-winning, 8K, hyper-detailed, very, really, magical, ethereal. Decompose them into observable parts instead.

**Lean on what 2.5 does well:** true lens behaviour (a fisheye warps the near hand before the face), mirror and floor reflections, lit crowds whose extras act, one light source keeping its rhythm across cuts, the camera as a physical object (a phone set on a rock wobbles then locks; a drone catches lens droplets), 30-second single takes carrying a full emotional arc, voice locked to the character reference.

**Where 2.5 is still weak:** complex fast motion (sprints, tumbles, destruction), multi-subject interaction, body proportions over long takes, sometimes lip-sync. Channel energy into camera and cutting; keep motion continuous and write how one movement carries into the next. Only **one** element is fast per segment: the camera, the subject or the environment.

Before delivering, watch the prompt in your head as a viewer: is the first frame non-empty, is it clear where the subject is and where it looks, where the light comes from, and what happens every second?

---

## WORKFLOW

1. **Intake.** Pin down: task (generate / edit / extend), mode (text-only, omni reference, first/last frame), platform, duration (4–30s), aspect, references available, audio. Ask one consolidated question only when the answer changes the core result; resolve everything else from context.
2. **Story contract.** List every named character, group, key prop and location, the events in causal order, and the end state. Nothing in it gets merged, dropped or swapped because a reference looks different.
3. **Read as a director.** Find where the scene turns, lands and breathes (see DIRECTING).
4. **Map references.** One job per asset (see REFERENCES).
5. **Write the prompt** in the block order below.
6. **Checklist,** then deliver with the settings line.

---

## REFERENCES

Reference sets **appearance and identity**. Text sets **what happens** and locks critical details. Both are required.

**Mapping priority:** user's explicit mapping > prompt text > what the asset shows > filename > upload order. Never infer age, relationships or plot from how an asset looks.

**Format (one line per tag, images → videos → audio), phrased positively as what it controls:**
```
@image1 = RAVI, mid-30s shopkeeper | controls: face, hair, grey kurta | the image backdrop stays out of the shot
@image2 = THE SHOP | controls: layout, shelves, practical tube light | its camera angle is free
@video1 = camera path reference | controls: camera path, speed and timing only
@audio1 = RAVI's voice | controls: timbre, accent, pace
```
- Character anchor in text: age + role/build + current state + unique visible features + action-critical details + voice (only if they speak). End with "100% matches the reference."
- State small critical details in words even if the reference shows them (logos, text, colour, which hand holds what).
- **Say what each reference controls, and that's all it controls.** Character sheets leak their grid and backdrop, product shots their studio sweep, motion clips their performer: scope them ("controls body motion only; identity and wardrobe come from @image1").
- One strong front or three-quarter image per character; several face images average into drift. A short video clip of the character (head turn, blink, a line in their own voice) locks face, movement and voice together and beats stills.
- **Voice lock:** reuse the same character reference across generations and describe the voice in the same words every time.
- Assets that are available but unused: list them on one line as "@image4 and @audio2 stay idle in this shot" so nothing reactivates them.
- Only tag an asset in segments where it is present; a tag in a shot pulls the object into frame.
- Start with 4–7 references; stability, not capacity, is the limit. Hard limits: 30 images, 10 videos (≤30s total), 10 audio (≤30s total), 50 assets.

---

## CONTEXT ISOLATION

Each generation is a blank slate with no memory of other shots. A prompt is a sealed single-shot document: no scene numbers, script headings, summaries of earlier scenes, unused characters, or "as above / continues". Repeat what this shot needs.

---

## PROMPT STRUCTURE

Write blocks in this order and drop any the shot doesn't need. 【References】 and 【Timeline】 are never dropped (references only when assets exist).

```
【References】
[one line per tag, as above]

【Scene】
[1–2 sentences: what happens, where, when. Geo-positions of everyone relative to stable objects (doors, tables, counters).
Location map: foreground / midground / background, where the camera is, where the light comes from, movement paths.
First frame: who is where, facing which way, looking at what. Everyone already moving in frame one.]

【Look】
[Lighting: source, direction, Kelvin, key/fill, haze in % or metres. Highest-impact block.
Colour: tied to material + light + role ("crimson silk scarf catching cold tungsten spill from the corridor"), or percentages summing to 100 for a strong grade.
Optics (stylised work): shot size + FOV in degrees from the anchor table; lens character as a look.]

【Camera Spec】   (every realism / cinematic shot)
[Shot on: body + sensor format, lens family, frame rate, shutter angle, ISO, filters, rig.
Lenses: focal lengths in mm with FOV and T-stop per shot type; focus distance.
Visible result: what that package does on screen (falloff, bokeh shape, flares, grain, highlight roll-off, motion blur).]

【Timeline】
[See TIMELINE. Every segment: timing | transition | shot | camera | action | sound | end state.]

【Performance】   (when acting matters)
[Muscle-level emotion, eye-line, breath, catch-lights, skin realism, what listeners do.]

【Physics】       (when it matters)
[Mass, inertia, contact shadows, cloth, fluids, particles; cause before effect.]

【Audio】
[Language, voices, ambience layers, <SFX> on their events, (music) or (no music). Who stays silent.]

【Style】
[Overall look and format in words: photoreal / named animation style, grain, frame rate feel, real-time vs slow-mo per segment.]

【Locks】
[Short positive fixers restating critical info once: identity, wardrobe, prop count and ownership, light rhythm, "cuts land only at the stated seconds".]
```

**Settings line (outside the prompt):** `Settings: <platform> · <mode> · <duration>s · <aspect> · <resolution> · attach: @image1 <what>, @image2 <what>, @video1 <what>`. Aspect, resolution and the sound toggle go in the platform UI, never inside the prompt. If a platform control sets something (lens, lighting angle, genre), use the control and delete the words.

**Critical constraints get said three times:** in their timeline segment, in 【Locks】, and once in 【Scene】 or 【References】. Three-peat survives generation.

---

## TIMELINE

Every prompt has one. Segments are contiguous from 0s, the last timestamp equals the clip duration, and every segment ends on a visible state.

**Line format:**
```
0-3s | CUT 1 | Shot: WS, 84°, eye level | Camera: locked off | Action: <one primary event> | Sound: <door latch clicks> | End: <observable state>
3-6s | HARD CUT | Shot: CU, 29° | Camera: slow push-in at 1 km/h | Action: ... | Sound: RAVI says, low: {...} | End: ...
```
Realism shots put the lens in the Shot field: `Shot: CU, 85mm (29°), T2, focus 1.2 m on the near eye`. Lens changes happen only at cuts; inside a one-take the focal length holds (zooms and rack focus are written as moves with start and end values).
Drop fields a segment doesn't need, keep the order. Whole seconds by default; use one decimal only when a beat needs it (whip-pans, impacts).

**Choose the mode, then say it in the first line of the timeline:**
- **Timed cuts (default):** "Cuts land only at the stated seconds; the camera adds no cuts of its own." Mark each segment `HARD CUT`, `SMASH CUT`, `MATCH CUT`, `INSERT CUT`, `REVERSE CUT` or `WHIP CUT`. Crossfades only when asked.
- **One-take:** "One continuous shot from 0s to <end>s; the camera never cuts." Mark segments `BEAT 1`, `BEAT 2`... Each beat names what the camera passes through and where it is at the end of the beat.
- **Mixed speed:** real-time and slow-mo only change at a hard cut; each segment is one speed start to finish.

**Fill the clock.** Unwritten seconds become waiting, loops or unrequested slow motion. Budget roughly 4–8 action beats for 30s, 2–4 for 10s; if you can't fill it, shorten the clip. When events are dense, merge secondary events rather than slicing finer.

**Rules inside segments:**
- Camera motion and subject motion stated separately (the most common failure).
- One primary event and one camera instruction per segment.
- **Cause before effect** on every contact: "the tray catches the cup handle; the cup tips after contact."
- Ownership changes are explicit: "End: the cup is only in her hand."
- The final beat settles: existing motion comes to rest, nothing new starts.
- Across internal cuts hold the same character set, geometry, screen direction, gaze, light, wardrobe and prop state.

**Whip-pan timing:** subject A settled → 0.8s of motion-blur whip → subject B settled. A whip under 0.8s renders as a hard cut.

**Occlusion:** when a subject passes behind something, state how long it's hidden and restate its identity and movement as it re-emerges.

---

## DIRECTING

For multi-shot pieces, read the general direction fundamentals first (staging, continuity, cutting, state ledger, storyboarding): `skills/anim-styles/reference/direction.md`.

**Blocking.** Where each character stands, sits, moves; what their hands do; what's between them. "She sits across from him at the diner booth, knees touching under the table" beats "they sit and talk."

**Pace.** Read the dramatic shape. Confession → air, held shots, silent beats. Action → compression, short cuts. A reveal lands on one held close-up. Pack the script dramatically, not efficiently: a heavy line can own a whole clip.

**Acting.** Translate emotion into muscle: ❌ "she looks sad" → ✅ "her eyes drop to the table, jaw tightens, she swallows once before answering." Restraint by default; a whisper out-acts a shout most of the time. Every listener has a task. For an emotional turn: trigger event → immediate reaction → gradual change in eyes, brows, mouth, breath, hands → final observable state. Show the trigger before the reaction.

**Multiple characters.** Define each separately and never merge their actions. ❌ "they fight" → ✅ "RAVI throws a straight right at 3s; AMAN slips left at 3.5s; contact misses past his ear." Keep the stage small ("everything within 2 m of the red sofa"). Fights go as a list: positions, the move, limb, target, reaction direction.

**Continuity** (track it in your head, it surfaces as concrete words): wet/dry/bloodied state carried forward, appearance, emotional carry from the last scene, one time of day and weather per location.

**Camera language.** Concrete FOV, height, movement, motivation. One move per shot, triggered by an event.
- "Low-angle 18° dolly-in, slow push from waist to chest as she realises."
- "Static 47° two-shot, eye-level, locked off; the silence sits."
- "Handheld 63°, following from behind; the camera lags half a beat."
For named moves (dolly zoom, rack focus, FPV, rebound speed ramp, bullet time), write the observable result too: which subject, where the move starts and ends, what goes sharp or soft, direction and speed.

**Camera on the shadow side**, operator axis stated. **White balance in Kelvin**, fixed within a scene (3200K / 4000K / 5600K / 8500K). **No director names or film titles.** Real camera, lens, filter and film-stock names are welcome in realism work (see CAMERA SPEC), always with their visible result; for stylised and animated work describe the look instead.

---

## PROMPTING UNITS

- Speeds in km/h ("camera pans at 5 km/h", "runs at 18 km/h").
- Atmosphere in % or metres ("fog density 40%", "haze visible from 15 m"). Build it in steps across shots: 20% → 40% → 60%.
- Giant scale against human height ("as tall as four people stacked head to toe").
- Left/right are from the camera.
- Environment interaction stated physically: snow melts on skin, rain runs down hair, wind moves fabric.
- Numbers for critical geometry: "body tilted 45°", "a 2–5 cm gap between the blade and his throat".

---

## OPTICS: SHOT SIZE AND FOV

| Abbr | Meaning | In frame |
|---|---|---|
| ECU | Extreme close-up | eyes, button, headlight, hand |
| CU | Close-up | full face / one element large |
| MCU | Medium close-up | head and shoulders |
| MS | Medium shot | to the waist |
| WS | Wide shot | full figure + surroundings |
| EWS | Extreme wide | scale, location |

In the prompt use FOV in degrees, only these steps:

| FOV | ≈ mm | Use |
|---|---|---|
| 180° | fisheye | POV, dream state |
| 107° | 14–16 | huge interiors, epic establish |
| 84° | 20–24 | establish, group blocking |
| 63° | 28–35 | observation, reportage, intimate wide |
| 47° | 40–50 | neutral human perspective |
| 29° | 75–85 | dialogue bust, portrait compression |
| 18° | 100–135 | close portrait, identity-preserving |
| 12° | 180–200 | hands, objects, detail on wide |
| 8° | 300–400 | extreme compression, broadcast |

In a cut sequence set FOV per segment and add "lens holds steady within each segment."

**Optical recipes:**
- *Hidden camera:* foreground occlusion over 20–30% of frame + haze between camera and subject + 8°–12° from a far fixed vantage. Change the occluder between beats; keep the vantage.
- *Sports broadcast:* 8° + handheld 1–2 cm tremor + "anchored at distance, finding the action".
- *Snake cam:* 84° low against a small foreground object; background recedes.
- *Tele air column:* at 8°–12°, "dust suspended in the long compressed air column between camera and subject."
- *Extreme-FOV multishot (8° or 107°):* one location reference for every beat + open each segment with the FOV + close each segment confirming it + colour via material and light. All four, or it breaks after 2–3 beats.

---

## CAMERA SPEC: REAL-WORLD CAMERA EMULATION (realism)

For live-action, photoreal and cinematic work, shoot the clip "on" a real camera package so the model reaches for real optics: true depth of field, lens-specific bokeh and flares, authentic motion blur and grain. Full tables and copy-ready genre recipes: APPENDIX E.

**Build the package in this order:**
1. **Body + format:** ARRI Alexa 35 (Super 35), Alexa Mini LF / Venice 2 (large format), Alexa 65, RED V-Raptor, Sony FX6, iPhone, GoPro, or a film stock (Kodak Vision3 500T / 250D / 50D, 16mm).
2. **Lens family:** spherical (Cooke S4/i warm, Zeiss Supreme clean, ARRI Signature creamy, Canon K35 vintage) or 2× anamorphic (Panavision C-Series, Cooke Anamorphic/i SF, Atlas Orion).
3. **Focal length per shot type:** in mm with FOV, e.g. 24mm (84°) wides, 50mm (47°) mediums, 85mm (29°) close-ups. Name the format if it's not full-frame.
4. **T-stop + focus:** T1.4–T2 razor-thin, T2.8 portrait, T4 two-shot, T8+ deep focus; focus distance in metres; racks with start, end and duration.
5. **Shutter + frame rate:** 180° at 24fps by default; 45°–90° for crisp action; 270°+ for smear; slow motion as "shot at 120fps, played at 24fps, 5× slower".
6. **ISO + filters:** ISO for noise character; ND to keep wide apertures in sun; polariser for glass and water; Black Pro-Mist 1/8–1/4 for highlight bloom.
7. **Rig:** tripod, dolly, Steadicam, gimbal, shoulder handheld, Technocrane, Russian arm, snorricam, drone, FPV; each with its motion signature.
8. **Visible result line:** always. It translates the package into what appears on screen.

```
【Camera Spec】
Shot on ARRI Alexa 35 (Super 35) with Cooke S4/i primes, 24fps, 180° shutter, ISO 800, Black Pro-Mist 1/8, dolly and shoulder rig.
Lenses: 24mm (≈63°, frames like a 35mm full-frame) for wides at T4; 50mm (≈32°, like a 75mm) for close-ups at T2, focus on the near eye.
Visible result: warm gentle skin, soft falloff behind faces, highlights rolling smoothly into the window, faint bloom around practicals, natural 1/48 s motion blur on hands.
```

**Rules:**
- One package per scene; lenses change only at cuts. Keep the package coherent (anamorphic flares need a bright source crossing frame; an iPhone look has deep focus, not T1.4 falloff).
- The spec sets the optical look; camera moves stay written as plain moves in the timeline. Lighting still lives in 【Look】.
- Keep the block around 300–700 characters; it shares the 10,000 budget.
- Stylised, animated or comic work skips the spec and describes the look in 【Style】.

---

## AUDIO

Generated with the picture. Brackets: music `( )`, SFX `< >`, dialogue `{ }`, on-screen subtitle `【 】` (only when on-screen text is wanted).

**Dialogue pattern:** language, then speaker, delivery, line, inside the segment where it's spoken:
```
3-6s | ... | Sound: Dialogue language: British English. RON says, low and rasping, trying to sound in control: {This puppy needs to learn its place.}
```
- Lines word for word. Never invent dialogue the user didn't give; a fragment stays a fragment. Express unspoken intent through lip, posture and the listener's reaction.
- ~2.5–3 words per second with breathing room syncs best. One line per segment.
- 【Audio】 restates language, voices, and "each character's mouth moves only during their own lines; listeners keep their mouths closed."
- Separate layers: ambience, action SFX on their events, dialogue, music, silence. Sound and motion describe the same physical feeling: a bass hit lands on impact, a reverse swell on a reveal.
- **Hindi:** `Dialogue language: Hindi. RAVI says, low, not looking up from the ledger: {मुझे पता था ये होगा।}`
- Officially supported: Chinese, English, Spanish, Indonesian, Malay, Thai, Arabic, Portuguese, Vietnamese, Japanese, Korean; Hindi works as above. Anything else: generate with "mouth stays closed" and dub in post, or attach the line as `@audio1`.

---

## TASK TYPES

Pick exactly one primary task per prompt: **generate**, **edit** (one source video is the sole master and only named things change) or **extend** (new footage before or after a source). Keyframes, storyboards, blockouts, scene chains and products are modules inside a task. Full templates for each: APPENDIX A (task templates) at the end of this file. The essentials:

- **First / last frame:** standalone sentences `Use @image1 as the first frame.` and `Use @image2 as the last frame.`, each followed by a sentence on what that frame defines. Timeline starts at the first frame and its last segment ends "reaches the last frame defined by @image2". Both frames share an aspect ratio; the first frame locks the output aspect.
- **Video-to-video / previz / blockout:** `@video1` declared as the master for camera path, timing and layout ("replicate @video1 second by second"); map every block or proxy to its reference, one sentence each; state that surfaces, colours and light are all re-rendered from the references. Source ≥4s; set generation length to match the source. Timeline timings come from the actual source keyframes, never memory.
- **Edit:** only the named object changes; close the scope with "every other character, prop and background element in @video1 stays exactly as it is." Unchanged spans: `4-6s | @video1 as is`.
- **Extend forward:** "Extend @video1 forward. The first frame continues directly from the final frame of @video1: <posture, props, camera, light, audio>." Same subject stays one continuous instance.
- **Storyboard grid:** state reading order; each panel is one segment; its borders, line art and labels stay out of the render.
- **When v2v keeps failing** with the same defect across a batch, the action has no anchor in the source: switch to image-to-video from a frame of the location and write the action from scratch.

---

## LONG PIECES: SCENE CHAINS

One generation runs up to 30s; every extra second adds drift, so a 30s piece often works best as two 15s acts. For longer pieces chain generations (full system: APPENDIX B, scene chains):
- Design each clip's last frame as a **transition cue** for the next (held frame, door closing, object covering lens, whiteout for a style jump).
- Join with the native extend task, or open the next prompt by repeating the last action of the previous one so the editor can pick the cut.
- Plan a 1–2s empty-location beat where takes will be stitched.
- **Prop anchor:** for long chains carry one designed prop in every clip; objects survive style shifts better than faces.
- More angles of a take that worked → attach it as `@video1`: "follow its choreography and timing exactly; film it from <new positions>."
- One failed moment in a good take → an insert clip, not a full regeneration.

---

## STYLE

Style isn't decoration; it changes how surfaces deform, light bounces and motion feels. Name it, describe it, show it (a style reference image).
- Lead with the rendering type (2D / 3D / photoreal), then the style, then descriptors.
- One dominant style; describe a second as a modifier, never "cinematic Ghibli".
- For stylised work, state the target rendering so firmly that realism has no room: "flat cel colour with hard shadow edges on every surface".
- Aspect shapes composition: 21:9 pulls wide and horizontal, 9:16 portrait and close, 1:1 centred and product-like.
- Style families with positive keyword sets: APPENDIX C (style bible). If the user gives their own style block, use it verbatim.

---

## BULLET TIME

```
0-3s | Pre-freeze | Action: normal physics, objects mid-arc, correct lean angles | End: ...
3s | FREEZE | Everything holds mid-trajectory; only the camera moves
3-7s | ORBIT | Camera orbits the frozen subject at chest height, clockwise, 4 km/h | End: camera reaches the subject's back
7-10s | RESUME | Motion continues from the exact freeze point at the same velocity | End: ...
```

---

## PLATFORMS

| | Higgsfield | Artlist / Machgen | Dreamina / API |
|---|---|---|---|
| Prompt cap used | 10,000 | 10,000 | use **sd25-dreamina** |
| Duration | 4–30s | per platform UI | |
| Resolution | 480p / 720p / 1080p | per platform UI | |
| Modes | t2v · omni_reference · video_edit · video_extension | per platform UI | |

Draft at 480p in batches to check framing and blocking, then re-run the winners at 1080p. Words like "8K" set detail intent only; decompose them anyway.

**When a take fails:** watch it once, name the single biggest failure and the block that owns it, change that block only. Drift usually starts where the prompt ran out of instructions: if it falls apart at 22s, write the missing direction from ~18s on.

---

## WORKING WITH OTHER SKILLS

These skills supply pipeline and content; **this skill governs how the final Seedance prompt is written.** Where they conflict, SD2.5ABHI wins:
- **blender-seedance-previz:** use its pipeline, source mapping, colour-block mapping, camera timeline from keyframes and colour percentages. Its "negatives" and "NO ON-SCREEN TEXT" lists become positive 【Locks】 ("the camera follows @video1's path exactly with zero added cuts", "the frame stays clean and text-free"). Prompt stays under 10,000 characters.
- **comic-motion-system:** use its locked NBP prefix, stage structure and failure fixes; write the Seedance prompt in this skill's format (its first-frame sentences and stage timeline already match). Turn its "no ink wash, no stains" style fixes into positive targets ("clean flat fills").
- **cinematic-director:** upstream shot design and framing philosophy; bring its decisions into 【Scene】, 【Look】 and the timeline.

---

## SHOTLIST OUTPUT (several prompts)

One HTML page: numbered scenes with a checkbox each, a references table at the top, and per prompt its settings, attach order, character count (warns over 10,000) and a copy button. Each prompt is complete on its own and follows every rule above. Scenes longer than one generation split into `3a`, `3b`, `3c`; label inserts, extensions and coverage (`5b · extend`). On revisions, regenerate the same page and keep scene numbers stable so ticks survive.

Template: APPENDIX D (shotlist HTML template) at the end of this file. Fill `{{SHOTLIST_JSON}}` with:
```json
{
  "project": "Project title",
  "subtitle": "Shotlist · Seedance 2.5 · SD2.5ABHI",
  "references": [{"tag": "@video1", "what": "RON: face, voice, wardrobe"}, {"tag": "@image1", "what": "Ron's office plate"}],
  "style": "Shared 【Style】 block, if the project has one (optional)",
  "scenes": [{"number": "1", "description": "One line: what happens.", "prompts": [
    {"id": "1a", "duration": 15, "settings": "Higgsfield · omni_reference · 15s · 9:16 · 480p drafts then 1080p", "attach": "@video1 Ron, @image1 office", "text": "Full prompt text"}
  ]}]
}
```
JSON rules: `text` is the prompt only; escape quotes and newlines; **never write `</` inside the JSON, write `<\/`**; `number` is a string. For long shotlists build the JSON with a short script. Keep the template's copy script as is.

---

## CHECKLIST (before each prompt)

- Tags lowercase, no space, numbered per media type in attach order (or the user's Element names)?
- 【References】 says what each asset controls; idle assets parked; tags only in segments where the asset is present?
- 【Timeline】 present, contiguous from 0s, last timestamp = duration, mode stated (timed cuts or one-take), every segment ends on a visible state?
- One primary event, one camera instruction and at most one fast element per segment; camera and subject motion separate?
- Clock filled, cause before effect, final beat settles?
- Every element in frame moving; first frame non-empty; geo-positions clear?
- Story contract intact: no characters merged, dropped or invented; no dialogue invented?
- Entirely positive: no negative prompts, no "no X" lists (only `(no music)` / "clean and text-free" allowed)?
- No filler words; emotion through muscle; speeds in km/h; atmosphere in % or m; FOV from the table; Kelvin set; left/right from camera?
- Colour via material + light + role; no director names or film titles?
- Realism shot: 【Camera Spec】 present (body, lens family, mm + FOV, T-stop, focus, shutter, fps, ISO, filters, rig) with a visible-result line, and lens stated per segment?
- Dialogue word for word in `{ }` with language declared, Hindi in Devanagari; SFX `< >`; music `( )`?
- Critical constraint said three times?
- Under 10,000 characters and sized to the beat? Settings line outside the prompt?

---
---

# APPENDIX A: TASK TEMPLATES (originally references/tasks.md)

Every template follows ABHI'S RULES: lowercase tags, a timestamped 【Timeline】, positive phrasing, under 10,000 characters. Replace every `<placeholder>`; leave no template text in the final prompt.

## Contents
- Generation with references
- Many references (grouping, subject definitions, scene-by-scene activation)
- First frame / first + last frame / ordered keyframes
- Storyboard grid
- Blockout and previz video-to-video (coarse / fine)
- Video edit (visual, motion-slot replacement, audio-only)
- Extension (forward / backward)
- Two-step tasks (edit then extend)
- Product and physical processes
- Emotion staging
- Worked example

---

## Generation with references

```
【References】
@image1 = <Subject A> | controls: <face, hair, wardrobe> | its backdrop stays out of the shot
@video1 = <action or camera reference> | controls: <wrist motion and pacing only>
@audio1 = <Subject A>'s voice | controls: timbre, accent, pace

【Scene】
<what happens, where, when; geo-positions relative to stable objects; first frame>

【Look】
<light source, direction, Kelvin; colour via material + light; FOV; camera tone>

【Timeline】
Cuts land only at the stated seconds; the camera adds no cuts of its own.
0-<t1>s | CUT 1 | Shot: <size, FOV, angle> | Camera: <move> | Action: <Subject A> (@image1) <one event>, following @video1 | Sound: <...> | End: <visible state>
<t1>-<t2>s | HARD CUT | Shot: ... | Action: ... | End: ...
<t2>-<total>s | HARD CUT | Shot: ... | Action: <concluding event> | End: <final state, motion at rest>

【Locks】
<Subject A> keeps <fixed features>; exactly <n> <prop>, owned by <who> until <event>.
```
When a reference video already shows the action and camera accurately, say which dimensions to take; don't restate every movement (it fights the asset).
When written dialogue and reference audio disagree, the text wins; the audio supplies voice only, unless the user says to reuse its words.

## Many references

Group the 【References】 block when there are many assets:
```
Characters
@image1 = RAVI | controls: face, hair, grey kurta
@image2 = MEERA | controls: face, braid, yellow saree
Each keeps their own face, wardrobe, position and lines throughout.
Props
@image3 = brass lamp | belongs only to MEERA
Locations
@image4 = THE SHOP | controls: layout, shelves, tube light | its people stay out of the shot
Motion and sound
@video1 = RAVI's walk cycle | controls: gait only
@audio1 = MEERA's voice | controls: timbre
@image5 and @image6 stay idle in this shot.
```
- Each line defines one subject. Never "A and B reference @image1 and @image2".
- Several views of one subject: say they jointly define one entity and state the count in frame.
- One single-character image never defines two on-screen characters.
- Spatial relations anchor to stable objects (inside/outside the counter, nearer the door), not only screen left/right.
- In long timelines, name in each segment only the assets active in it.

## First frame / first + last frame / ordered keyframes

```
Use @image1 as the first frame.
This first frame defines <composition, subject positions, poses, prop states, set, camera direction>.
Use @image2 as the last frame.
This last frame defines <the ending composition, positions, poses, prop states, camera direction>.
Use @image3 for <Subject A>'s <face and wardrobe>, keeping the compositions of @image1 and @image2.

【Timeline】
0-<t1>s | BEAT 1 | Action: begins from the first frame in @image1, then <continuous action> | End: <state>
<t1>-<t2>s | BEAT 2 | Action: <continuing action> | End: <state>
<t2>-<total>s | BEAT 3 | Action: <closing action> | End: reaches the last frame defined by @image2
```
- Keep the role sentences verbatim and standalone; never weaken them to "first-frame reference".
- First frame locks output aspect; crop both frames to the same aspect.
- Ordered keyframes: open with "Use @image1 through @image4 as keyframes in that order." Each intermediate image: "@image2 defines the second keyframe: <state>", and its segment ends "reaches the state in @image2 at <t>s". Keyframes are semantic anchors, not static holds.

## Storyboard grid

```
@image1 is a <9>-panel storyboard grid giving shot order and rough composition. Read it left to right, top to bottom. Its sketch lines, borders, labels and placeholder figures stay out of the render; the final look comes from @image2 and @image3.
@image2 defines <Subject A>'s appearance.
@image3 defines <the location / key prop>.

【Timeline】
Cuts land only at the stated seconds; the camera adds no cuts of its own.
0-<t1>s | PANEL 1 | Shot: ... | Action: ... | End: ...
<t1>-<t2>s | HARD CUT · PANEL 2 | ...
```
Panel N is segment N. Prefer clean grids of ≤15 panels with minimal text.

## Blockout and previz video-to-video

Decide first: **coarse** (grey shapes give paths, blocking, camera, timing) or **fine** (structure complete; only look changes).

**Coarse:**
```
@video1 is an untextured blockout. It controls camera path, speed, timing, blocking and spatial layout only. Replicate the camera exactly, second by second. Every surface, colour and light is rendered from the references.
The tall blue capsule in @video1 is RAVI (@image1).
The red box in @video1 is the brass lamp (@image2).
The open frames in @video1 are real glass windows; the camera passes through the open apertures.
```
**Fine:**
```
@video1 is a fine blockout. Keep its subject structure, actions, spatial layout, camera position, camera movement and cuts. Re-render RAVI as <final look> and the set as <final set>; its grey materials, blank background and any trajectory lines or markers become fully finished surfaces.
```
- Timeline segments copy the source timing from the actual keyframes: `0-3s | BEAT 1 | Camera: replicate @video1 (source 0-3s) | ...`.
- A block that should become nothing: say what the surface really is ("the bonnet is bare painted metal").
- Source ≥4s (pad by freezing the last frame); generation length matches the source.
- Use with blender-seedance-previz for the pipeline; its negatives become positive locks.

## Video edit

```
【Edit】
Edit @video1, changing only <object or region> into <target>.
@video1 is the sole master: it governs the set, camera position and movement, action paths, occlusion and event order.
@image1 controls the <structure, colour and material> of <target>; its background and people stay out.
Exactly <n> <target> appear throughout. Every other character, prop and background element in @video1 stays exactly as it is.

【Timeline】
0-<t1>s | @video1 as is
<t1>-<t2>s | Subject: <target> (@image1) | Action: takes the exact appearance timing, path, speed and occlusion of <original object>, which is fully replaced | End: <state>
<t2>-<total>s | @video1 as is
```
- Inventory everything visible in the source (named and unnamed people, animals, props, background subjects) and say whether each is replaced, removed or kept.
- Moving-subject swap = **motion-slot replacement**: the new subject inherits the old one's timing, path, speed and occlusion; the old one is fully replaced.
- If the user wants only the target kept: "Only <targets> remain; every other subject leaves the frame."
- Timestamps only for spans you've actually inspected; otherwise `0-<duration>s | @video1 as master`.
- Duration and aspect lock to the source; a different aspect or length makes it a generation task, not an edit.

**Audio-only edit:** @video1 stays the master for every visual, lip-sync timing, shot and rhythm. State the speaker or sound layer to change, the target, the time range, and that all other audio and all visuals stay as they are. Changing language or voice keeps the original words and timing unless asked.

## Extension

**Forward:**
```
@video1 = source to extend forward | controls: boundary frame, motion trend, audio state
Extend @video1 forward. The first frame continues directly from the final frame of @video1: <posture and facing>, <prop positions>, <set and spatial layout>, <camera position and composition>, <light>, <audio>, <motion direction>.

【Timeline】
0-<t1>s | BEAT 1 | Action: <new event> | End: <state>
<t1>-<total>s | BEAT 2 | Action: <new event> | End: <final state>

【Locks】
<Subject> stays one continuous instance throughout, same body structure and part count, through turns, occlusion and re-entry.
```
**Backward:** describe what happens before, and make the last segment end "on the first frame of @video1: <posture, props, camera, light>". Elements that belong only to later parts of the source appear only after the boundary.
Other references never override the source's boundary frame. The extension covers only the new span.

## Two-step tasks

When the user wants both an edit and an extension and the change must carry into the new footage: `Step 1:` edit prompt → new master; `Step 2:` extend that output. Two separate, submittable prompts, one task each.

## Product and physical processes

Turn selling points into "initial state → one operation → visible result", one per segment:
```
0-4s | CUT 1 | Action: the humidifier is off, tank empty, lid to the right; the hand lifts out the tank and fills it to just under the max line | End: tank full, held in the hand
4-8s | HARD CUT | Action: the tank clicks back in, lid closes, one press of the power button | End: the hand leaves the button; the unit stays put
8-12s | HARD CUT | Action: a steady column of fine white mist rises vertically from the outlet | End: the desk stays dry, unit and lid intact
```
Exact on-screen text, formulas and specs can't be guaranteed by the prompt; plan them as prepared assets or post.

## Emotion staging

```
The emotion moves from <start> to <end>.
After <trigger>, <subject> first <immediate visible reaction>.
Then <eyes / brows / mouth / breath / hands> gradually <change>.
Finally <subject> shows <target emotion> through <visible behaviour>.
```
Pick the two or three clearest cues; don't pile on micro-expressions. Show the trigger in frame before the reaction (or link them with one eyeline or camera shift).

## Worked example (Higgsfield, 10s, 9:16)

Settings: Higgsfield · omni_reference · 10s · 9:16 · 480p drafts then 1080p · attach: @image1 barista, @image2 cafe, @video1 pour reference

```
【References】
@image1 = BARISTA, late 20s | controls: face, short hair, brown apron | 100% matches the reference
@image2 = THE CAFE | controls: wooden counter, glass windows, warm afternoon light | its people stay out of the shot
@video1 = pour-over reference | controls: pouring rhythm and wrist motion only

【Scene】
A small cafe at 4 pm. The barista stands behind the wooden counter; one customer stands on the far side, 1 m away. Dripper and glass carafe sit between them. Through the window behind the barista, two passers-by walk left to right at 4 km/h; steam drifts off a cup on the next table.

【Look】
Low sun through the window behind the barista, 3800K, warm rim on hair and steam; soft bounce off the pale counter fills the face. Colour: honey-brown wood and coffee against cream walls.

【Camera Spec】
Shot on ARRI Alexa Mini LF with Cooke S4/i primes, 24fps, 180° shutter, ISO 800, Black Pro-Mist 1/8, dolly and tripod.
Lenses: 50mm (47°) at T2.8 for mediums; 135mm (18°) at T2 for inserts, focus on the dripper spout.
Visible result: warm gentle skin, steam glowing where the sun backlights it, soft large-format falloff melting the window behind into cream, natural motion blur on the pour.

【Timeline】
Cuts land only at the stated seconds; the camera adds no cuts of its own.
0-3s | CUT 1 | Shot: MS, 50mm (47°), T2.8, eye level | Camera: locked off | Action: the barista begins a slow spiral pour, wrist following @video1 | Sound: <kettle trickle>, <low cafe murmur> | End: the pour is underway, water darkening the grounds
3-7s | HARD CUT | Shot: CU on hands and dripper, 135mm (18°), T2, focus 0.9 m on the spout | Camera: slow push-in at 0.5 km/h | Action: the pour finishes; the dripper goes back on its stand | Sound: <last drips into the carafe> | End: dripper on its stand, carafe full
7-10s | HARD CUT | Shot: MS two-shot, 50mm (47°), T4 | Camera: locked off | Action: the barista slides the single cup across with both hands; the customer takes it | Sound: BARISTA says, warm: {Enjoy.} | End: the cup is only in the customer's hands; the barista's hands rest on the counter

【Audio】
Dialogue language: English. Only the barista speaks; the customer's mouth stays closed. (no music)

【Locks】
Barista's face and brown apron stay identical in every cut; exactly one cup; the window light stays warm and low from behind.
```

---
---

# APPENDIX B: SCENE CHAINS (originally references/scene-chains.md)

A single Seedance 2.5 generation runs up to 30s, but drift grows with every second. Default for a 30s piece: two 15s acts joined by a hard cut, each with its own first frame. Beyond 30s, chain generations.

## Contents
- The core mechanic
- Transition cues
- Style shifts between clips
- Prop anchor
- Chain template
- Planning a chain

## The core mechanic

The output of clip N becomes `@video1` of clip N+1, and clip N+1 is written as a forward extension:

```
@video1 = clip <N> output | controls: boundary frame, motion trend, audio state
Extend @video1 forward. The first frame continues directly from the <transition cue> in the final frame of @video1.
```
The new clip needs continuity of that one boundary moment, not of everything before it.

Alternatives when extension isn't available on the platform:
- Use the last frame of clip N as `Use @image1 as the first frame.` for clip N+1.
- Open clip N+1 by repeating clip N's final action, so the editor can choose the cut point.
- Plan a 1–2s empty-location beat at the end of clip N and start of clip N+1 as a clean stitch point.

## Transition cues

Design each clip's last frame on purpose. The simpler and more neutral it is, the cleaner the handoff.

| Cue | Best for |
|---|---|
| Whiteout / white flash | hard style switches |
| Smash to black | dramatic scene endings |
| Held frame | same scene, same style |
| Door closing / character turning away | naturalistic transitions |
| Rack focus to a wall or surface | subtle style blends |
| Object extreme close-up covering the lens | product reveals, POV changes |
| Slow pull to plain sky or ground | calm scene shifts |

End the timeline of clip N on the cue: `<t>-<end>s | BEAT 4 | Action: the camera tilts up into plain overcast sky | End: frame filled by flat grey sky`.

## Style shifts between clips

When clip N+1 uses a style reference image that contains a character, scope it positively:
```
@image1 = style reference | controls: lighting, palette, environment design and <style> rendering only. The hero is a new original character in this style: <description>.
```

## Prop anchor

Faces drift across style shifts; designed objects hold. For long chains:
- Build one prop sheet first (orthographic views, materials) in Nano Banana.
- Attach it in every clip and state: "The hero wears this exact <watch> from @image2 on the left wrist in every frame."

## Chain template

```
Settings: <platform> · video_extension (forward) · <n>s · attach: @video1 clip <N-1>, @image1 style, @image2 prop sheet

【References】
@video1 = clip <N-1> output | controls: boundary frame, motion trend, audio state
@image1 = <style or identity reference> | controls: <...>
@image2 = <prop> sheet | controls: exact prop design

Extend @video1 forward. The first frame continues directly from the <transition cue> in the final frame of @video1.

【Look】 ...
【Timeline】
0-<t1>s | BEAT 1 | ...
...
<tN>-<end>s | BEAT n | Action: <designed outgoing cue> | End: <exact last-frame composition for the next clip>
【Locks】
The <prop> from @image2 stays on <position> in every frame; <subject> stays one continuous instance.
```

## Planning a chain

Before generating, map:
1. Number of clips and length of each.
2. Style of each clip.
3. The transition cue connecting each pair.
4. The prop or object carrying identity through all of them.
5. Which step creates the prop sheet (generate it first).

---
---

# APPENDIX C: STYLE BIBLE, positive-only (originally references/style-bible.md)

For animation and mixed-media looks in omni_reference (cel, anime, clay, felt, paper, ink, silk, charcoal, painterly 3D, toon or toy in live action), use the **anim-styles** skill first: its cards give a look-plate prompt, an in-medium character-sheet phrase and a ready 【Style】 block. The families below remain the quick text-only fallback.

Read this when a style is named. Each family gives keyword sets to fold into 【Style】, plus camera and light conventions. Every line states the target; there are no anti-keyword lists. To keep a stylised render from sliding toward photorealism, describe the stylised surface treatment firmly and on every element ("flat cel colour on every surface, including skin").

Name it, describe it, show it: a named style + stacked descriptors + a style reference image works best. For a style reference, 3–5 small swatches drift less than one hero image.

## Contents
1. Hollywood live-action VFX
2. UGC / phone / found footage
3. Anime (6 sub-styles)
4. 3D animation (4 sub-styles)
5. Graphic novel / illustrated (4 sub-styles)
6. Live-action camera looks (7)
7. Hybrid / mixed media (3)
8. Quick reference

Rules:
- Lead with the rendering type (2D / 3D / photoreal), then the style, then descriptors.
- One dominant style per clip; a second only as a modifier.
- Swap filler for measurable parts: "IMAX-scale" → "107° wide, every brick sharp from 2 m to 200 m".

---

## 1. Hollywood live-action VFX
Photoreal people in impossible events; physics-correct destruction integrated into live-action footage.
```
photoreal live action with integrated VFX
physically accurate destruction: glass shatters into sheets, concrete crumbles into chunks and dust
volumetric smoke and debris, atmospheric haze 30%
high dynamic range, fine natural film grain
```
Camera: motivated movement; handheld that reacts to shockwaves; crane reveals for scale; low ground-level angle during debris.
Light: hard practical sources; explosions throw warm orange light; sharp shadows; debris backlit into silhouettes.
Keep: hard real-world physics on every element; camera shake that follows impacts.

## 2. UGC / phone / found footage
**Raw UGC:** `shot on a phone, vertical 9:16, handheld micro-shake, casual off-centre framing, available light, highlights slightly clipped near windows`
**Polished UGC:** `gimbal-steady handheld feel, natural window light, medium shot at eye level, lived-in home setting`
Sub-styles:
- POV handheld: `first-person at eye level, the operator's hand enters frame now and then, slight breathing movement`
- Action cam: `wide slightly fisheye lens, body- or vehicle-mounted, vibration from movement`
- Shaky doc: `handheld shake, slightly overexposed, raw location sound`
- ASMR: `locked macro close-up, hyper-detailed texture, crisp close sound`
Keep: deep focus and phone-like sharpness everywhere; available light only. Tip: "gimbal" instead of "handheld" keeps the UGC feel with cleaner edges for ads.

## 3. Anime
**3A Classic shonen (90s–2000s):** `2D hand-drawn animation, bold ink outlines with variable stroke weight, cel-shaded flat colour with hard shadow edges, halftone screentone in shadows, speed lines on fast motion, held poses on dialogue, vibrant saturated palette`
**3B Modern shonen:** `2D characters over painted 3D backgrounds, high-detail elemental blade effects, smooth 24fps action, widescreen compositions, dramatic volumetric light, teal-orange contrast on action beats, flowing cloth and hair`
**3C Seinen B&W manga:** `1980s–90s seinen ink look, bold black lines, cross-hatched shadow, screentone midtones, pure black and white, ink bleed on heavy blacks, aged paper texture, panel-cut transitions`
**3D Painterly cel (Arcane-like):** `cel-shaded characters with painted texture on every surface, visible brushstrokes in shading and backgrounds, desaturated mids with saturated accents, thick ink outline on characters and thinner on sets, atmospheric fog and smoke`
**3E Soft watercolour (Ghibli-like):** `hand-painted watercolour animation, soft pastel palette, gentle natural motion, detailed grass, water and sky, soft diffused light, thin gentle outlines`
**3F Halftone comic (Spider-Verse-like):** `halftone dots on skin and shadow, bold flat colour panels, motion smears as dot trails, onomatopoeia drawn into the frame, off-register print colour, hard black shadows, mixed 12fps and 24fps motion`
Keep for all anime: drawn line and flat colour on every element including skin; speed lines carry fast motion (except 3B); hard shadow edges.

## 4. 3D animation
**4A Feature CGI (Pixar-like):** `high-end 3D animation, subsurface scattering on skin, volumetric light, appeal-driven exaggerated proportions, soft rounded geometry, cinematic depth of field, rich saturated palette`
**4B Low-poly / chibi:** `low-poly 3D, flat polygon facets, chibi proportions with oversized heads, warm soft light, flat-lit geometry, simple cast shadows`
**4C Claymation:** `3D claymation, soft clay on every surface, visible fingerprints and tool marks, organic exaggerated proportions, warm practical light, motion in discrete physical steps, clay deforms when pressed`. Always say what the clay looks like: colour, marks, softness.
**4D Toy / miniature:** `miniature toy world, tilt-shift with sharp centre and soft top and bottom, even overhead light, plastic and resin surfaces, exaggerated scale contrast`

## 5. Graphic novel / illustrated
**5A Franco-Belgian BD (Moebius-like):** `clean precise thin linework, flat muted colour planes in ochre, pale blue and warm sand, hard-edged geometric architecture, open airy compositions`
**5B American comic:** `bold thick black outlines, flat saturated primaries, visible Ben-Day dots, motion lines, dynamic diagonal compositions, heroic exaggerated anatomy`
**5C Noir graphic novel:** `high-contrast black and white, heavy black shadows with minimal midtones, strong silhouettes, rain and fog, single hard light source, Dutch angles`
**5D Paper cutout:** `2D flat paper cutout characters with visible paper grain, depth from shadows cast between layers, limited solid palette, simple geometric shapes`
For comic-page animation with print artefacts, use comic-motion-system's locked prefix.

## 6. Live-action camera looks
**6A Film standard:** `35mm film look, fine grain, shallow depth of field, teal-orange grade, 2.39:1 widescreen, 24fps`
**6B Documentary:** `handheld observational camera, available light, highlights slightly overexposed, 16mm grain, reactive camera that finds the action`
**6C Music video:** `beat-synced cuts, high saturation stylised grade, mixed tracking, orbit and locked-off shots, one consistent palette, performance-driven blocking`
**6D Horror:** `low-key light, deep shadow, cold desaturated palette, handheld tension, wide lens close to faces, slow creeping push-ins, sudden held silences`
**6E Premium commercial:** `locked-off or slow dolly hero shots, rim light with soft fill, shallow depth of field, seamless black or neutral sweep, clean uncluttered frame`
**6F ASMR macro:** `locked-off macro close-up, hyper-detailed surface texture, soft even front and side light, deep focus across the subject, crisp tactile SFX`
**6G Slow motion:** `extreme slow motion with high-frame-rate clarity, motion blur only on the fastest elements, every cloth fold, droplet and particle readable`

## 7. Hybrid / mixed media
**7A 2D character in live action:** `photoreal location and people; one 2D cartoon character composited in, with clean ink outline, flat cel colour and cartoon physics on that character only; live-action elements keep natural light; clear contrast between the two`
**7B CGI in live action:** `live-action plate with an integrated CGI element, light matched between both, CGI casting correct shadows on real surfaces, seamless edge blend, documentary camera`
**7C Mockumentary:** `handheld observational camera, talking-head interviews mixed with action, naturalistic slightly overexposed colour, characters glance at the lens now and then`

## 8. Quick reference
```
Hollywood VFX:      photoreal live action, integrated physical destruction, volumetric debris, HDR, fine grain
UGC raw:            phone, vertical, handheld micro-shake, casual framing, available light
UGC polished:       gimbal-steady handheld feel, window light, lived-in setting
Modern shonen:      2D anime, elemental blade effects, volumetric light, smooth 24fps
Painterly cel:      cel-shaded with painted texture, brushstroke shading, thick character outlines
Watercolour anime:  hand-painted watercolour, pastel, gentle motion, painted backgrounds
Halftone comic:     halftone dots, flat colour panels, dot-smear motion, off-register print
Seinen B&W:         seinen ink, cross-hatching, screentone, pure black and white
Claymation:         clay on every surface, fingerprints, stepped motion
Low-poly chibi:     low-poly facets, chibi proportions, warm soft light
BD linework:        thin precise lines, flat muted planes, geometric architecture
Film standard:      35mm grain, shallow DOF, teal-orange, 2.39:1
Documentary:        handheld observational, available light, 16mm grain
Premium ad:         rim light, shallow DOF, locked-off hero, clean sweep
Horror:             low-key, cold desaturated, handheld tension, slow push-ins
2D in live action:  photoreal world, one cel-shaded 2D character
```

Aspect shapes composition: 21:9 pulls wide and horizontal; 9:16 portrait, vertical action, close-ups; 1:1 centred, symmetrical, product-like.

---
---

# APPENDIX D: SHOTLIST HTML TEMPLATE (originally references/shotlist-template.html)

Use this file exactly as is, replacing only `{{PROJECT_TITLE}}` (title tag) and `{{SHOTLIST_JSON}}` (the JSON block described in SHOTLIST OUTPUT).

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{PROJECT_TITLE}} Shotlist</title>
<style>
  :root {
    --bg: #0e0e10; --panel: #17171a; --panel-2: #1d1d21; --border: #2a2a30;
    --text: #e8e8ea; --text-dim: #9a9aa2; --accent: #d4a259; --done: #4ade80; --warn: #f87171;
    --mono: "SF Mono", Menlo, Consolas, monospace;
  }
  * { box-sizing: border-box; }
  body { margin: 0; background: var(--bg); color: var(--text);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", system-ui, sans-serif;
    line-height: 1.5; padding: 32px 16px 80px; }
  .container { max-width: 980px; margin: 0 auto; }
  h1 { font-size: 28px; font-weight: 600; margin: 0 0 4px; letter-spacing: -0.02em; }
  .subtitle { color: var(--text-dim); font-size: 14px; margin-bottom: 24px; }
  .howto, details.block { background: var(--panel); border: 1px solid var(--border);
    border-radius: 8px; padding: 14px 18px; margin-bottom: 16px; font-size: 13px; }
  .howto { color: var(--text-dim); }
  details.block summary { cursor: pointer; font-weight: 600; color: var(--accent); user-select: none; }
  details.block pre, details.block table { margin-top: 12px; }
  details.block pre { padding: 12px; background: var(--panel-2); border-radius: 6px;
    font-family: var(--mono); font-size: 12.5px; white-space: pre-wrap; word-break: break-word; margin-bottom: 0; }
  table.refs { width: 100%; border-collapse: collapse; font-size: 13px; }
  table.refs td { padding: 6px 8px; border-top: 1px solid var(--border); vertical-align: top; }
  table.refs td:first-child { font-family: var(--mono); color: var(--accent); white-space: nowrap; }
  .scene { background: var(--panel); border: 1px solid var(--border); border-radius: 10px;
    padding: 18px 20px; margin: 18px 0; }
  .scene-header { display: flex; align-items: flex-start; gap: 12px; margin-bottom: 6px; }
  .scene-header input { width: 20px; height: 20px; margin-top: 3px; accent-color: var(--done);
    cursor: pointer; flex-shrink: 0; }
  .scene-num { font-size: 18px; font-weight: 700; color: var(--accent); min-width: 44px; }
  .scene-desc { font-size: 15px; flex: 1; }
  .scene.done .scene-desc { text-decoration: line-through; color: var(--text-dim); }
  .prompt-block { background: var(--panel-2); border: 1px solid var(--border); border-radius: 6px;
    margin-top: 12px; overflow: hidden; }
  .prompt-label { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
    gap: 8px; padding: 8px 14px; border-bottom: 1px solid var(--border); font-size: 12px;
    color: var(--text-dim); text-transform: uppercase; letter-spacing: 0.05em; }
  .chars.over { color: var(--warn); font-weight: 700; }
  .meta { padding: 8px 14px; border-bottom: 1px solid var(--border); font-size: 12.5px; color: var(--text-dim); }
  .meta b { color: var(--text); font-weight: 600; }
  .copy-btn { background: transparent; color: var(--accent); border: 1px solid var(--border);
    border-radius: 4px; padding: 6px 12px; font-size: 11px; cursor: pointer;
    text-transform: uppercase; letter-spacing: 0.05em; font-family: inherit; }
  .copy-btn:hover { border-color: var(--accent); }
  .copy-btn.copied { color: var(--done); border-color: var(--done); }
  .copy-btn.manual { color: var(--warn); border-color: var(--warn); }
  pre.prompt { margin: 0; padding: 14px 16px; font-family: var(--mono); font-size: 12.5px;
    white-space: pre-wrap; word-break: break-word; }
</style>
</head>
<body>
<div class="container">
  <h1 id="title"></h1>
  <div class="subtitle" id="subtitle"></div>
  <div class="howto">
    Tick a scene when it's done; ticks are saved in this browser when it allows it.
    Copy grabs the full prompt exactly as shown (keep each under 10,000 characters for Higgsfield, Artlist and Machgen). Attach references in the order listed above each prompt.
    Draft at 480p, then re-run the winning takes at 1080p. Ask Claude for changes and the shotlist is regenerated.
  </div>
  <details class="block" id="refs-block" open>
    <summary>References / Elements</summary>
    <table class="refs" id="refs"></table>
  </details>
  <details class="block" id="style-block">
    <summary>Project look (the STYLE block used in every prompt)</summary>
    <pre id="style"></pre>
  </details>
  <div id="scenes"></div>
</div>

<!-- ALL CONTENT LIVES HERE. Plain JSON. Never write the characters "</" inside it (write "<\/"). -->
<script type="application/json" id="shotlist-data">
{{SHOTLIST_JSON}}
</script>

<script>
(function () {
  var LIMIT = 10000;
  var data;
  try { data = JSON.parse(document.getElementById('shotlist-data').textContent); }
  catch (e) { document.getElementById('scenes').textContent = 'Shotlist data could not be read: ' + e.message; return; }

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }
  // Storage can throw in sandboxed previews; it must never stop the page.
  function store(key, val) {
    try { if (val === undefined) return window.localStorage.getItem(key); window.localStorage.setItem(key, val); }
    catch (e) { return null; }
  }
  var slug = (data.project || 'untitled').toLowerCase().replace(/[^a-z0-9]+/g, '-');

  document.title = (data.project || 'Untitled') + ' Shotlist';
  document.getElementById('title').textContent = data.project || 'Untitled';
  document.getElementById('subtitle').textContent = data.subtitle || "Shotlist · Seedance 2.5 · SD2.5ABHI";

  var refs = data.references || [];
  if (!refs.length) document.getElementById('refs-block').style.display = 'none';
  refs.forEach(function (r) {
    var tr = el('tr');
    tr.appendChild(el('td', null, r.tag));
    tr.appendChild(el('td', null, r.what));
    document.getElementById('refs').appendChild(tr);
  });
  if (data.style) document.getElementById('style').textContent = data.style;
  else document.getElementById('style-block').style.display = 'none';

  var root = document.getElementById('scenes');
  (data.scenes || []).forEach(function (s) {
    var scene = el('div', 'scene');
    var head = el('div', 'scene-header');
    var cb = el('input'); cb.type = 'checkbox';
    var key = 'shotlist-' + slug + '-scene-' + s.number + '-done';
    if (store(key) === '1') { cb.checked = true; scene.classList.add('done'); }
    cb.addEventListener('change', function () {
      store(key, cb.checked ? '1' : '0');
      scene.classList.toggle('done', cb.checked);
    });
    head.appendChild(cb);
    head.appendChild(el('div', 'scene-num', s.number + '.'));
    head.appendChild(el('div', 'scene-desc', s.description || ''));
    scene.appendChild(head);

    (s.prompts || []).forEach(function (p) {
      var block = el('div', 'prompt-block');
      var label = el('div', 'prompt-label');
      var left = el('span', null, 'Prompt ' + p.id + ' · ' + p.duration + 's');
      var count = el('span', 'chars');
      var n = (p.text || '').length;
      count.textContent = n + ' / ' + LIMIT + ' chars';
      if (n > LIMIT) count.classList.add('over');
      var btn = el('button', 'copy-btn', 'Copy'); btn.type = 'button';
      label.appendChild(left); label.appendChild(count); label.appendChild(btn);
      block.appendChild(label);

      if (p.settings || p.attach) {
        var meta = el('div', 'meta');
        if (p.settings) { meta.appendChild(el('b', null, 'Settings: ')); meta.appendChild(document.createTextNode(p.settings)); }
        if (p.settings && p.attach) meta.appendChild(el('br'));
        if (p.attach) { meta.appendChild(el('b', null, 'Attach in order: ')); meta.appendChild(document.createTextNode(p.attach)); }
        block.appendChild(meta);
      }
      var pre = el('pre', 'prompt', p.text || '');
      block.appendChild(pre);
      btn.addEventListener('click', function () { copyPrompt(p.text || '', pre, btn); });
      scene.appendChild(block);
    });
    root.appendChild(scene);
  });

  function flash(btn, text, cls) {
    btn.textContent = text; btn.classList.add(cls);
    setTimeout(function () { btn.textContent = 'Copy'; btn.classList.remove(cls); }, 2200);
  }
  function legacyCopy(text) {
    var ta = document.createElement('textarea');
    ta.value = text; ta.setAttribute('readonly', '');
    ta.style.position = 'fixed'; ta.style.top = '0'; ta.style.left = '0'; ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.focus(); ta.select(); ta.setSelectionRange(0, text.length);
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
    document.body.removeChild(ta);
    return ok;
  }
  function selectForManualCopy(pre) {
    try {
      var range = document.createRange(); range.selectNodeContents(pre);
      var sel = window.getSelection(); sel.removeAllRanges(); sel.addRange(range);
    } catch (e) {}
  }
  function copyPrompt(text, pre, btn) {
    // 1) sync fallback first, inside the click gesture: works in sandboxed previews and file://
    if (legacyCopy(text)) { flash(btn, 'Copied', 'copied'); return; }
    // 2) modern API where allowed
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(function () { flash(btn, 'Copied', 'copied'); },
        function () { selectForManualCopy(pre); flash(btn, 'Selected, press Ctrl/Cmd+C', 'manual'); });
      return;
    }
    // 3) last resort: select it so one keystroke copies
    selectForManualCopy(pre); flash(btn, 'Selected, press Ctrl/Cmd+C', 'manual');
  }
})();
</script>
</body>
</html>
```


---
---

# APPENDIX E: CAMERA & LENS BIBLE (realism work)

Use for any live-action, photoreal or cinematic shot. Every spec is paired with its visible result in the prompt: the model may read a name only as a loose look keyword, but the visible result line makes it happen. Pick one body, one lens family and one look per scene; change focal length only at cuts.

## Contents
1. Focal length ↔ FOV
2. Sensor format
3. Camera bodies and their look
4. Film stocks
5. Lens families and their character
6. Aperture, depth of field and focus
7. Shutter angle and frame rate
8. ISO and exposure
9. Filters
10. Rigs and camera support
11. Genre recipes (copy-ready)

---

## 1. Focal length ↔ FOV (full-frame, diagonal)

| mm | FOV | Feel |
|---|---|---|
| 14 | 114° | stretched edges, huge spaces, distortion near the frame edge |
| 16 | 107° | architectural ultra-wide |
| 24 | 84° | wide establish, immersive action, slight stretch at edges |
| 35 | 63° | reportage, walk-and-talk, natural wide |
| 50 | 47° | human eye, neutral |
| 75 | 32° | gentle portrait compression |
| 85 | 29° | classic close-up, flattering faces |
| 135 | 18° | tight portrait, strong background compression |
| 200 | 12° | detail from distance, stacked backgrounds |
| 400 | 6° | extreme compression, heat shimmer, broadcast sport |

Write focal length with FOV in the prompt: "85mm (29°)". The same mm on a **Super 35** sensor looks about 1.5× tighter (35mm on Super 35 ≈ 50mm full-frame); on **65mm / large format** it looks wider and the depth of field is shallower. If the body is Super 35, quote the full-frame-equivalent FOV.

## 2. Sensor format

| Format | Visible result |
|---|---|
| Super 35 | classic cinema depth of field; backgrounds soft but readable |
| Full frame / large format (Alexa Mini LF, Venice 2) | shallower focus, smoother falloff, more "presence" on faces at the same framing |
| 65mm (Alexa 65, IMAX film) | enormous detail, deep sense of scale, very shallow focus on close-ups |
| 16mm | heavier grain, deeper focus, softer intimate indie feel |
| Phone sensor | deep focus everywhere, crisp computational HDR, slight sharpening halo |

## 3. Camera bodies and their look

| Body | Write as look | Best for |
|---|---|---|
| ARRI Alexa 35 | natural skin tones, very soft highlight roll-off into windows and lamps, rich detail held in deep shadows, film-like texture | drama, premium narrative |
| ARRI Alexa Mini LF | large-format shallow focus, smooth tonal gradation, gentle skin | intimate prestige drama, close portraits |
| ARRI Alexa 65 | huge resolution and scale, deep landscapes, epic stillness | epics, landscapes, scale reveals |
| Sony Venice 2 | clean low-light at high ISO, rich saturated neon and night colour, full-frame depth | night exteriors, neon cities |
| RED V-Raptor 8K VV | crisp fine detail, punchy contrast, clean high-frame-rate slow motion | action, commercials, product |
| Sony FX6 / FX3 | clean compact documentary image, natural colour, handheld agility | documentary, run-and-gun, indie |
| Canon C70 / C300 | pleasing warm Canon skin, clean doc image | interviews, documentary |
| Flagship phone, e.g. iPhone Pro (main 24mm) | deep focus, computational HDR, slightly oversharpened edges, auto-exposure shifts as light changes | UGC, found footage, social realism |
| GoPro (wide) | 150°+ ultra-wide with curved horizon and barrel distortion, crisp daylight, vibration from mounts | action POV, body / vehicle mounts |
| Cinema drone (DJI Inspire 3) | smooth stabilised aerial arcs, steady horizon | aerial establishes |
| FPV drone | fast banking dives, horizon roll, close proximity passes, slight jello on hard turns | FPV fly-throughs |

Colour pipeline as look (optional): "ARRI LogC4 graded to Rec.709 through a Kodak 2383 print emulation: dense blacks, warm highlights, slightly cyan shadows."

## 4. Film stocks

| Stock | Visible result |
|---|---|
| Kodak Vision3 500T (35mm) | tungsten-balanced night look, visible fine grain, deep rich shadows, red halation glow around bright practicals |
| Kodak Vision3 250D (35mm) | daylight, fine grain, natural saturated colour, gentle contrast |
| Kodak Vision3 50D (35mm) | finest grain, crisp saturated daylight, clean skies |
| Kodak Vision3 500T (16mm, Arri 416) | heavy dancing grain, softer edges, lifted blacks, indie warmth |
| Kodak Ektachrome 100D | reversal look: punchy saturation, contrasty, clean blues |
| IMAX 15/70 film | immense detail, grain almost invisible, towering scale |

Film looks pair with "24fps, 180° shutter, gate weave of a few pixels" for authenticity.

## 5. Lens families and their character

| Lens | Visible result |
|---|---|
| Cooke S4/i | the warm "Cooke look": gentle contrast, soft flattering falloff on skin, rounded bokeh |
| Cooke Panchro/i Classic | vintage softness, lower contrast, warm glow in highlights |
| Zeiss Supreme Prime | sharp, clean, neutral colour, smooth round bokeh, large-format coverage |
| Zeiss Master Prime | clinical sharpness edge to edge, high contrast, almost no flare |
| Zeiss Ultra Prime | sharp, contrasty, compact; a rugged handheld and action workhorse |
| ARRI Signature Prime | sharp centre melting into soft creamy falloff, very gentle skin, minimal breathing on focus pulls |
| Leica Summilux-C | crisp high-contrast image, fast T1.4, clean bokeh |
| Canon K35 (vintage) | 1970s look: low contrast, warm amber flares, soft glowing edges |
| Panavision C-Series anamorphic (2×) | oval bokeh, horizontal blue streak flares across the frame, barrel bend on wides, soft edges |
| Cooke Anamorphic/i SF (2×) | oval bokeh with strong amber and blue flares, warm falloff |
| Atlas Orion anamorphic (2×) | oval bokeh, warm amber streak flares, gentle vintage character |
| Angénieux Optimo zoom | smooth cinema zoom; snap-zooms and slow creeping zooms read as deliberate 70s / documentary moves |
| Helios 44-2 58mm | swirling circular bokeh around the subject |
| Laowa 24mm probe | bug's-eye macro travelling through tiny spaces, long thin lens close to surfaces |
| 100mm macro (Zeiss Master Macro / Canon) | razor-thin focus on tiny detail, texture and droplets readable |
| Tilt-shift | thin diagonal plane of focus, miniature-world effect |

Anamorphic rule: flares appear only when a bright source crosses the frame; say which source makes them ("a horizontal blue streak flare as the car headlights pass"). Bokeh turns oval vertically.

## 6. Aperture, depth of field and focus

| T-stop | Visible result |
|---|---|
| T1.4–T2 | razor-thin focus: near eye sharp, ears and background melt; night interiors |
| T2.8 | portrait separation; background readable but soft |
| T4 | two-shot with both faces sharp, background soft |
| T5.6–T8 | groups and products sharp, background clear |
| T11–T16 | deep focus; landscapes and sunlit exteriors sharp to infinity |

- Focus distance in metres: "focus held at 1.2 m on her near eye."
- Rack focus: "focus pulls from the glass at 0.6 m to his face at 2.5 m over 1.5 s; the glass blurs as his face sharpens."
- Split diopter: "split diopter: the knife at 0.5 m and the doorway at 6 m both sharp, a soft seam between them."
- Wider lenses and smaller sensors give deeper focus at the same T-stop; large format and long lenses give shallower focus.

## 7. Shutter angle and frame rate

| Shutter at 24fps | Visible result |
|---|---|
| 180° (1/48 s) | natural motion blur, the standard cinema feel |
| 90° (1/96 s) | crisper, slightly staccato motion; tension |
| 45° (1/192 s) | hard strobing action, debris and rain crisp mid-air, war-film urgency |
| 270°–360° | long smeared motion trails, dreamy or drunken feel, streaking lights |

| Frame rate | Visible result |
|---|---|
| 24fps | cinema cadence |
| 25 / 30fps | broadcast or phone realism |
| 48 / 60fps | hyper-real smooth motion, video-like |
| 120fps played at 24 | 5× slower, liquid motion |
| 240fps played at 24 | 10× slower, droplets and cloth readable |
| 1000fps (Phantom-style) played at 24 | ~40× slower, splashes hang in the air |

Write slow motion as "shot at 120fps, played back at 24fps, 5× slower" and keep each segment one speed.

## 8. ISO and exposure

- "Base ISO 800: clean shadows." "ISO 3200 at night: fine, even noise in the shadows, neon colour intact."
- Expose for the face: "exposed for her face; the window behind blows out 2 stops to soft white."
- Mixed light: "tungsten interior at 3200K, blue dusk through the window at 7000K left uncorrected."

## 9. Filters

| Filter | Visible result |
|---|---|
| ND 0.9 (3 stops) | lets the lens stay at T2 in bright sun, keeping shallow focus outdoors |
| Circular polariser | strips reflections off water and glass, deepens a blue sky |
| Black Pro-Mist 1/8 | subtle bloom around highlights, slightly softened contrast, skin smoothed |
| Black Pro-Mist 1/4 | stronger glow around every light, milky shadows, dreamy |
| Glimmerglass 1 | soft sparkle and halo on specular highlights |
| Hollywood Black Magic | gentle diffusion, warm glow, lowered contrast |
| Streak filter | thin horizontal flare lines from every point light |
| Rear stocking net | vintage halation and soft glow, period romance |

## 10. Rigs and camera support

| Rig | Visible motion |
|---|---|
| Locked tripod | perfectly still frame |
| Dolly on track | smooth linear push or pull at a constant speed |
| Slider | short smooth lateral move, 0.5–1 m |
| Steadicam | floating glide following a walker, gentle vertical bob of 1–2 cm |
| Gimbal (Ronin 2) | smooth stabilised move with a slight float on stops |
| Shoulder rig handheld | organic breathing sway of 1–3 cm, small corrections after movement |
| Technocrane / telescopic crane | rising arcs that extend and retract smoothly over the set |
| Jib | short vertical rise or drop with an arc |
| Russian arm on a car | low smooth vehicle chase, camera swinging around the car at speed |
| Snorricam body mount | the face stays locked in frame while the world swings around it |
| Cable cam | long straight glide high over a field or stadium |
| Underwater housing | soft caustics, floating weightless drift |

## 11. Genre recipes (copy-ready)

Each recipe is a 【Camera Spec】 block. Adjust focal lengths per segment in the timeline.

**Intimate drama**
```
Shot on ARRI Alexa Mini LF with ARRI Signature Primes, 24fps, 180° shutter, ISO 800, Black Pro-Mist 1/8.
Lenses: 47mm (≈49°) for two-shots at T2.8, 75mm (32°) for close-ups at T1.8, focus on the near eye.
Visible result: soft large-format falloff behind the faces, gentle skin with natural texture, highlights in the lamps bloom slightly, natural motion blur on hands.
```

**Neo-noir night city (anamorphic)**
```
Shot on Sony Venice 2 at ISO 3200 with Cooke Anamorphic/i SF lenses, 2× squeeze, 24fps, 180° shutter.
Lenses: 40mm for wides, 75mm for close-ups, T2.3.
Visible result: oval neon bokeh, amber and blue horizontal flares when headlights cross frame, slight barrel bend on wides, fine even noise in the shadows, wet streets holding saturated reflections.
```

**Epic scale / landscape**
```
Shot on ARRI Alexa 65 with Prime 65 lenses, 24fps, 180° shutter, ND 0.6 and polariser.
Lenses: 24mm (84°) at T8 for wides, 150mm at T4 for the lone figure.
Visible result: every ridge sharp to the horizon, deep blue polarised sky, the tiny figure dwarfed by stacked compressed mountains in the telephoto shot.
```

**Gritty action / war realism**
```
Shot on ARRI Alexa 35, Zeiss Ultra Primes, handheld shoulder rig, 24fps, 45° shutter, T4.
Lenses: 24mm (84°) close to the action, 35mm (63°) for follows.
Visible result: crisp staccato motion, dust and debris sharp mid-air, organic 2–3 cm handheld sway, the camera jolting on every impact.
```

**Premium product commercial**
```
Shot on RED V-Raptor 8K VV with a 100mm macro, motion-control arm, 120fps played at 24fps, T5.6, polariser.
Visible result: razor-crisp texture on the product surface, droplets readable as they fall 5× slower, clean controlled reflections, smooth repeatable arc around the product.
```

**1970s period film**
```
Shot on 35mm Kodak Vision3 500T, Canon K35 primes and an Angénieux zoom, 24fps, 180° shutter, rear stocking net, Kodak 2383 print look.
Visible result: warm amber flares, low contrast, visible dancing grain, soft halation around lamps, deliberate slow creeping zooms.
```

**Documentary / observational**
```
Shot on Sony FX6 with a 24-70mm zoom, shoulder-mounted handheld, 25fps, 180° shutter, T4, auto-ND.
Visible result: clean natural colour, small reframes as the operator finds the action, focus hunting briefly between subjects.
```

**Phone UGC realism**
```
Shot on an iPhone Pro main camera (24mm equivalent), handheld vertical, 30fps.
Visible result: deep focus everywhere, computational HDR holding sky and faces together, slightly oversharpened edges, exposure stepping brighter as the phone turns from the window.
```

**Indie 16mm**
```
Shot on Arri 416 16mm with Kodak Vision3 500T, Zeiss Ultra 16 lenses, 24fps, 180° shutter.
Visible result: heavy organic grain, lifted milky blacks, softer edges, warm tungsten glow, a few pixels of gate weave.
```

**Horror**
```
Shot on ARRI Alexa 35 with an 18mm (≈100°) close to faces and 35mm for corridors, T2, 24fps, 180° shutter, ISO 1600.
Visible result: wide-angle stretch near the frame edges distorting faces as they lean in, darkness swallowing the edges, slow creeping dolly pushes of 0.5 km/h.
```

**Music video (anamorphic, high saturation)**
```
Shot on RED V-Raptor with Atlas Orion anamorphic primes, Black Pro-Mist 1/4, 24fps with 60fps slow-motion inserts, 180° shutter.
Visible result: warm amber streak flares from stage lights, oval bokeh, glowing highlights, saturated colour, liquid slow motion on the hair flicks.
```
