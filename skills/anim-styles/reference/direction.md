# Direction fundamentals

General craft for directing any short multi-shot piece: staging, continuity, cutting, gag timing, storyboarding.
Model-agnostic. Distilled 2026-11-12 from `research/reports/Continuity and storyboarding for AI video.md`
(full sources there). Tags: **[S]** sourced, **[W]** weakly sourced, **[I]** inference or our own test result.

**The one idea:** each shot shows a single idea so clearly it cannot be misread, and each cut hands the
viewer's eye, the geography and the state of every prop intact to the next shot. Staging, continuity editing
and physical comedy all punish the same thing: more than one idea, or more than one copy of an object, in a
single image.

## 1. Staging (what the audience can read)

- **One shot, one action, one acting character.** Others give a small held reaction. Two things that must
  happen are sequenced, never "while". [S]
- **Silhouette test.** Every key pose reads as a solid black shape, limbs clear of the body, with open frame
  for the move to travel into. [S]
- **Anticipate what matters.** A look at the prop before the reach, a wind-up before the throw. [S]
- **Expression, then body move, then new expression at the settle.** A face change during a big body move
  goes unseen. [S]
- **Secondary action never competes** with the main action; a still character stays alive with a moving hold. [S]
- **Stage gags wide, side-on and steady**, on a clear ground line, bodies separated by empty space. Body
  language is the joke; the camera angle can be the gag. [S]
- **Surprises enter from off-frame.** Anything inside the frame is known to everyone in it. [S]

## 2. Timing

- **Timing = frames an action takes; spacing = distance per frame.** At 24 fps: ones = 24 drawings/s, twos = 12,
  threes = 8. Rate also carries weight: heavy things on threes and fours, light things on ones and twos. [S]
- **Speed is a drawing, not blur:** a smear or multiple lasting one or two frames (0.04–0.08 s). [S]
- **About five frames (0.2 s) is the floor for an action to register** (Tex Avery). It is a floor, not a
  comfortable read. No reliable source gives a minimum readable shot or pose length. [S / gap]
- **A take lands by how abruptly it reaches the extreme,** not how far it distorts. [S]
- **Gag shape:** setup held, fast action, held result, at most one motivated reaction, out on the biggest
  laugh. Never cut away before the punch line lands. Cut fast while the audience is not anticipating; slow
  down once they are. [S for parts, I for the assembled shape]
- **Reaction scale follows the style:** snap wild takes for MGM-type slapstick, small held looks for dry
  comedy, no sudden takes in rubber hose. [S]

## 3. Continuity and cutting

- **Establish the whole space and everyone's position in the first or second shot.** Fix who owns screen left
  and screen right from it. [S]
- **Stay on one side of the line** between the subjects (or the line of travel). Restate each character's
  screen side and facing in every shot instead of naming the rule. To cross: a neutral head-on shot, a visible
  camera move, or a visible turn. [S]
- **Exits and entrances keep direction:** out frame right, in frame left. [S]
- **No near-duplicate shots back to back.** Change by a full shot size and preferably 30° of angle. [S]
- **Reuse two or three camera setups** with identical background and framing; returning to a known setup is the
  cheapest continuity anchor. [W]
- **Cut on movement,** after it has clearly started and before it finishes. Do not describe the whole action in
  both shots or it happens twice. [S]
- **Never cut between a cause and its effect, or an action and its reaction.** If a cut on an impact is
  unavoidable, repeat a beat of the impact at the head of the next shot. [S]
- **A look off-screen promises its target** in the next shot. [S]
- **Shot budget:** 3–5 shots for 15 s, 6–10 for 30 s as a default. Our pilots held 8 short cuts in 15 s when
  each had one event, and stated cut times drifted by up to a second: treat timestamps as budgets and set final
  timing in the edit. [W / I]
- **Emotion and story outrank continuity** (Murch: emotion 51%, story 23%, rhythm 10%, eye-trace 7%, screen
  plane 5%, 3D space 4%). Rules are defaults a gag may break on purpose. Generated video drifts far more than a
  crew does, so enforce the spatial rules harder in writing than those weights suggest. [S / I]

## 4. State and props

- **Keep a state ledger like a script supervisor's log:** light side and time of day, wardrobe, each
  character's screen side and facing, each prop's owner, hand, state and resting place. Later shots inherit the
  last change. [S for what is tracked, I for the format]
- **A prop has exactly one owner or one named resting place at every moment.** [I, confirmed by pilot 002: a
  board panel showing the prop already taken produced two props on screen]
- **A hand-off is its own beat** in a held two-shot: giver extends into the gap, receiver's hand closes,
  giver's hand opens and withdraws, nothing else moves, cut after the new owner settles. [I]
- **A change of state happens on screen with its cause visible, then holds.** [I]
- **Write absence as a visible positive state:** "both hands empty; the jalebi lies on the plate". [I]
- **Rule card before the beats:** one location, a closed prop list, who can affect whom, what never happens
  (after Chuck Jones's chase rules). [I]

## 5. Storyboarding

A board's job is to read fast, not to be art. A panel is one drawing of one beat; all panels sharing a camera
angle are one shot; a changed background means a cut. So an unchanged background already says "same shot,
time passing", and **the change of position between two panels is the arrow.**

**Before drawing**
1. Fix the stage line and lettered camera setups; draw the master (widest) panel first. [S]
2. Plan where each prop sits in every panel. [S]

**Each panel**
3. One beat, one verb. If the caption needs "and then", split the panel. [S]
4. Silhouette reads; subject is the highest-contrast area; character scale consistent within a setup. [S / W]
5. **The picture holds only the picture:** no arrows, numbers, labels, speed lines, ghost poses or inset
   close-ups. Order, timing and camera terms live in the prompt text. [I, confirmed by pilot 002: a red arrow
   rendered in the video]

**Motion without marks**
6. Subject move: start pose, contact or extreme pose, end pose on the identical background. [S for multi-panel, I for the three-pose wording]
7. Exit or entrance: in frame, at the frame edge, empty frame. [W]
8. Push-in: two panels, the second the inner framing of the first. Pan: two crops of one layout sharing a
   landmark. [S for start/end frames, I for the substitution]
9. State change: before and after panels with one visibly different element. [S]
10. Panel budget: 1 for a hold or reaction, 2 for a simple move, 3 for an action with anticipation and contact. [I]

**A prop changing owner, never drawn twice**
11. Exactly one instance of the prop per panel, where the ledger says it is at that beat. [I]
12. Three panels on one unchanged two-shot: (A) prop with the giver or at rest, receiver's hands open and
    empty; (B) prop in the clear gap at contact; (C) prop with the receiver, giver's hand open and empty. [I]
13. Before its cue the prop is only at its resting place, or absent from panels where it plays no part. [I]
14. Give the prop a distinct shape and a value that contrasts with both characters and the background. [I]

**Before approval**
15. Trace each mover across the panels: screen direction holds. [S]
16. Hook-ups: last pose of each shot matches the first pose of the next (position, limb, prop hand, facing).
    Compare them side by side. [S]
17. Check every panel against the geography sentence before anything else (pilot 002: the first board put a
    character on the wrong side of the counter). [I]
18. Cold read: the story follows with captions hidden. Count the beats aloud against the clock; holds overrun. [S / W]

## 6. When boards and references steer a video model

Weakest evidence in the research (platform guides and anecdotes), but it matches our pilots.

- **Marks inside a reference tend to come out in the video:** text, numbers, borders, sketch style, arrows.
  Clean the image; scoping words alone are not enough. [W / confirmed for arrows in pilot 002]
- **Give each reference one job** and say it. Unscoped references bleed light, framing and pacing. [W]
- **Location set:** clean establishing view, a second angle about 90° off, one landmark close-up, one
  light-direction sentence repeated verbatim. Our labelled 2x2 grid held the set across cuts in pilot 002; guides
  say separate images are usually more stable than a collage, so split the grid into separate images if a set
  drifts. [W / I]
- **Props:** a recurring prop gets its own reference, unheld, off the character sheet. [W]
- **Multi-view character sheets** are reported to cause duplicate characters on some models; ours have held so
  far. If twins appear, switch to a single view. [W]
- **Storyboard grids:** 15 panels or fewer, stated reading order, each panel's content repeated in text; they
  give order and rough composition, not exact frames. [W]

## 7. Not found by the research (do not state as fact)

Minimum readable shot or pose length; a standard panels-per-shot count; studio board-approval checklists;
sourced prop hand-off rules; a numeric minimum shot-size change; measured cut-time accuracy for any video model;
controlled tests of floor plans, labelled panels or grids. The standard textbooks were read only through
secondary summaries.
