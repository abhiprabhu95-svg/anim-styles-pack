# Omni prompt template (anim-styles + sd25-abhi)

Fill from the card. Leave no placeholder text in the final prompt. Under 10,000 characters.

```
【References】
@image1 = <HERO> | controls: design, proportions, colours and material | the plain ground and side-by-side layout stay out of the shot
@image2 = <SECOND CHARACTER> | controls: design, proportions, colours and material | the plain ground and side-by-side layout stay out of the shot
@image3 = <PROP> | controls: exact prop design | belongs only to <who>
@image4 = LOOK PLATE | controls: medium, palette, surface texture and background rendering only | its composition and camera angle are free
@image5 = TEXTURE SHEET | controls: how skin, hair, cloth, hard surfaces and sky are rendered, plus line and grain | a swatch chart only: its grid, gaps and close-up framing stay out of the shot

【Scene】
<what happens, where; positions relative to stable objects; first frame already in motion>

【Look】
<light as this medium shows it: painted shapes / practical miniature lamps / backlit fabric; Kelvin where it is real light>

【Style】
<card Style block, verbatim> <+ M1 smear module if needed> Every surface in every shot is rendered as on @image5.

【Timeline】
Cuts land only at the stated seconds; the camera adds no cuts of its own.
0-<t1>s | CUT 1 | Shot: <size, FOV> | Camera: <card default> | Action: <one event, with hold-then-burst timing> | Sound: <SFX> | End: <state>
...
<tN>-<end>s | HARD CUT | ... | End: <settled final state>

【Audio】
<card SFX bed>. (no music)

【Locks】
<card locks>. <identity, prop count and ownership>. Cuts land only at the stated seconds.
```

Settings line (outside the prompt):
`Settings: <host> · omni_reference · <n>s · <aspect> · 480p drafts then 720p/1080p · attach: @image1 <hero>, … @imageN look plate`

---

## Worked example: B1 Claymation, "Yeti Haircut" (source style 20), 15 s

Settings: <host> · omni_reference · 15s · 16:9 · 480p drafts then 1080p · attach: @image1 yeti, @image2 barber, @image3 look plate (barbershop set)

```
【References】
@image1 = YETI, a huge shaggy white clay yeti | controls: design, proportions, colours and material | the plain ground and side-by-side layout stay out of the shot
@image2 = BARBER, a tiny moustached clay barber | controls: design, proportions, colours and material | the plain ground and side-by-side layout stay out of the shot
@image3 = LOOK PLATE, the miniature barbershop set | controls: medium, palette, surface texture and set build only | its composition and camera angle are free

【Scene】
Inside a tiny hand-built barbershop. YETI (@image1) sits in a barber chair far too small for him at frame centre, towel at his neck, half his fur already trimmed. BARBER (@image2) stands on a stepladder at YETI's left shoulder, scissors raised. A striped barber pole turns outside the window behind them; trimmed fur lies in a pile on the checkerboard floor; a tonic bottle row sits on the shelf at right. First frame: scissors already snipping, pole turning, one fur curl falling.

【Look】
Warm practical miniature lamps, 3200K, key from camera-left above the mirror, soft directional shadows on the set wall, shallow depth of field of a macro lens on a tabletop set.

【Style】
Stop-motion claymation photographed on a hand-built miniature set. Every surface is soft modelling clay carrying fingerprints, tiny dents and tool marks; fur and hair are wool fibres in clumps that shift a little between frames. Motion is stepped: 12 poses per second shot on twos, each pose held, tiny position changes between frames, strong readable key poses. Faces change by re-sculpted poses: one shape, hold, next shape. Clay squashes where it is pressed and springs back in two or three steps.

【Timeline】
Cuts land only at the stated seconds; the camera adds no cuts of its own.
0-3s | CUT 1 | Shot: WS, 63°, eye level of the chair | Camera: locked off | Action: BARBER circles one step up the ladder and snips twice at the wild half of YETI's fur; YETI sits solemn and still, eyes forward | Sound: <scissors click-click>, <ladder creak> | End: BARBER leaning in, scissors open
3-5s | HARD CUT | Shot: ECU on scissors and fur, 12° | Camera: locked off | Action: clay scissors close through a wool lock; one white curl drifts down in stepped frames | Sound: <crisp snip>, <soft fibre rustle> | End: the curl lands on the fur pile
5-8s | HARD CUT | Shot: CU on YETI's face, 29° | Camera: slow push-in at 0.5 km/h | Action: his broad nose wrinkles in three sculpted steps, eyes widen, chest inflates; at the edge of frame BARBER freezes mid-snip, one eyebrow rising | Sound: <long inhale building> | End: YETI's head tipped back, mouth open, held one beat
8-11s | HARD CUT | Shot: WS, 63° | Camera: locked off; the set shakes once on the sneeze | Action: YETI sneezes; after the blast the towel, three tonic bottles and BARBER's moustache snap sideways, the ladder spins a half turn, trimmed fur erupts and fills the shop like snow; the pole outside wobbles | Sound: <huge clay-muffled AH-CHOO>, <bottles clink>, <ladder rattle> | End: fur drifting down everywhere
11-13s | HARD CUT | Shot: MS two-shot, 47° | Camera: locked off | Action: BARBER rises out of a fur drift wearing it like a wig, face flat; YETI looks down at him, ears lowering in two steps | Sound: <one fibre plop>, silence | End: the two hold eye contact
13-15s | HARD CUT | Shot: MS, 47° | Camera: slow push-in at 0.5 km/h | Action: BARBER blows one tuft off his nose, climbs one rung and snips once more; YETI's eyes close slowly | Sound: <puff of breath>, <single snip> | End: scissors closed, YETI's eyes shut, pole turning steadily

【Audio】
Small-room tabletop ambience, clay-soft footsteps, crisp scissor snips, wool rustle, glass clinks on contact. Both characters stay wordless. (no music)

【Locks】
Exactly two characters, YETI and BARBER, each appearing once. Every surface stays clay and wool with visible fingerprints. Motion stays stepped on twos in every cut. The camera sits on a tabletop tripod: locked or one slow push. Cuts land only at the stated seconds.
```
