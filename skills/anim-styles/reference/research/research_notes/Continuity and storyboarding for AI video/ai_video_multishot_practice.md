# Multi-shot continuity, spatial consistency and controlled cuts in multi-reference AI video (Seedance 2.0 / 2.5 and comparable models), late 2026

Source-quality key used throughout:
- **[Official-mirror]** = platform documentation that reproduces ByteDance's Seedance 2.5 prompt guide (fal.ai docs, corroborated by Atlas Cloud with the same numbers). I could not open the primary ByteDance / Volcano Engine / BytePlus page itself, so treat these as "official guidance as relayed by hosts".
- **[Official]** = the vendor's own page (Dreamina/CapCut, Kling, Google Cloud).
- **[Host guide]** = a hosting platform's own prompt guide (Higgsfield, Morphic, Luma, Runway).
- **[Practitioner]** = named-author write-up with a described production case.
- **[Vendor blog]** = marketing-style content with unverifiable scores; lowest weight.
- **[Paper]** = academic.
- **(snippet)** = I only saw the search-result summary, not the full page.

## 1. What do official docs and prompt guides say about multi-shot prompts, timestamps or shot lists, storyboard or grid images as references, and how many references are stable?

### Takeaway
For Seedance 2.5 the relayed official guidance is: up to 50 references are accepted but only about 1-8 distinct subject images are in the "comfortable" range; separate images beat collages; storyboard grids are supported (15 panels or fewer, clean line art, minimal text, stated reading order) but only convey order and approximate composition; and timestamps are time budgets, not frame-accurate cuts. Seedance 2.0 guides are stricter (9 images max, 4-5 assets recommended, timecodes called its weakest control), and Kling 3.0 is the only model here with an explicit UI for per-shot durations.

### Cited Findings

**Seedance 2.5 limits and recommended counts**
- [Official-mirror] Input limits: up to 30 images (each no larger than 4K), up to 10 videos (30 s combined), up to 10 audio clips (30 s combined), 50 materials in total. Recommended range is much lower: 1-8 distinct subjects across subject-reference images; 1-5 subjects for video refs, 5-10 s per subject video. — [fal.ai, How to use Seedance 2.5](https://fal.ai/learn/devs/how-to-use-seedance-2-5)
- [Official-mirror] Higher counts (9-12 subject images) can be tried but the guide states stability may decrease as the number of materials grows. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5); same numbers and the same warning in [Atlas Cloud, 7 Aug 2026](https://www.atlascloud.ai/blog/guides/how-to-write-seedance-2.5-prompts)
- [Official-mirror] When a subject needs multiple views, independent view images are usually more stable than a collage; Atlas Cloud repeats this as "use separate images, not a collage grid" for multiple angles of one subject. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5); [Atlas Cloud](https://www.atlascloud.ai/blog/guides/how-to-write-seedance-2.5-prompts)
- [Official-mirror] Bind every character, prop and scene to a specific reference, and select references per scene instead of using all at once. Vague mapping such as "images 1 through 4 define four characters" is a named failure mode. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5)
- [Official] Dreamina's page says Seedance 2.5 supports up to 50 assets in Omni-Modal Reference mode and 30-second generations; it recommends 2-3 portrait stills per lead character and one named primary reference with fixed traits repeated at each major beat. — [Dreamina / CapCut](https://dreamina.capcut.com/seedance/seedance-2-5-prompt)
- [Host guide] Higgsfield's guide says up to 50 reference images, 30 s max, up to 1080p native, and gives no recommended reference count. — [Higgsfield](https://higgsfield.ai/blog/seedance-2-5-prompting-guide)
- [Host guide] (snippet) Runway and Kapwing both report the 30 / 10 / 10 split; Kapwing attributes it to ByteDance documentation. — [Runway](https://runway.com/resources/seedance-2-5-prompt-guide); [Kapwing](https://www.kapwing.com/resources/how-to-prompt-seedance-2-5-a-guide-for-ai-video-creators/)
- [Host guide] (snippet) Morphic suggests ranking references: core characters, then key props/products, then scene, then overall style. — [Morphic Seedance 2.5 guide](https://morphic.com/resources/how-to/seedance-2-5-guide)

**Seedance 2.5 multi-shot structure and timestamps**
- [Official-mirror] No dedicated multi-shot syntax. Structure comes from stages (`[Stage 1]` with initial state, primary event, end state), numbered shots ("Shot 1: ..."), time ranges ("0-5 seconds:") and cut language ("cut to ..."). — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5)
- [Official-mirror] Timestamp ranges should be consecutive and non-overlapping. They allocate time budgets and are explicitly not frame-accurate edit points. One-second precision is for critical moments only (handoff, entrance/exit, transition, explicit beat). Relative timing ("three seconds after X ...") is supported. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5)
- [Official-mirror] Stage-based staging (one main change + one end state per stage) is the default; exact timestamps are for precise handoffs or cuts. — [Atlas Cloud](https://www.atlascloud.ai/blog/guides/how-to-write-seedance-2.5-prompts)
- [Official] Dreamina: write connected shots with timecoded beats (example 00-06, 06-14, 14-24, 24-30 s); to stop random cuts, state "single take" or an exact shot count and give every beat a time range. — [Dreamina](https://dreamina.capcut.com/seedance/seedance-2-5-prompt)
- [Host guide] Higgsfield structures prompts as one block with labelled sections (global style, scene, characters, location, first frame and blocking, shot-by-shot, optics, camera, physics, lighting, audio); shots end with "Hard cut"; some prompts carry a format line stating segment count, total duration and number of hard cuts; decimal time ranges ("7.2s to 11.6s") are used. It states a vague location is the most common reason a multi-shot sequence drifts between cuts. — [Higgsfield](https://higgsfield.ai/blog/seedance-2-5-prompting-guide)
- [Host guide] (snippet) Luma advises adding timestamps when timing is off, and says ByteDance's prompt guide covers first/last frames, multiple keyframes, storyboard grids and blockout references. — [Luma, Intro to Seedance 2.5](https://lumalabs.ai/learning-center/articles/intro-to-seedance-2-5)
- Conflict: (snippet) CometAPI describes Seedance 2.5 as better suited to one-take storytelling than rapid multi-shot stitching, against Higgsfield's 17-shot and 24-beat examples. — [CometAPI](https://www.cometapi.com/how-to-prompt-seedance-2-5/); [Higgsfield](https://higgsfield.ai/blog/seedance-2-5-prompting-guide)

**Seedance 2.5 storyboard grids, keyframes, blockouts**
- [Official-mirror] Storyboard grids: prefer no more than 15 panels; clean line art or simple diagrams; minimal text labels; state the reading order; describe each panel's action, shot size/camera move and audio in text. Grids communicate story order and approximate composition, not exact panel reproduction. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5)
- [Official-mirror] Atlas Cloud's version of the storyboard example prompt explicitly tells the model not to copy the sketch style or the text labels. — [Atlas Cloud](https://www.atlascloud.ai/blog/guides/how-to-write-seedance-2.5-prompts)
- [Official-mirror] Keyframes: open with "Use @Image 1 through @Image N as keyframes in this order" and describe each image's state; independent keyframe images are usually easier to align than several frames combined in one grid; keyframes control order and key states, not every frame. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5)
- [Official-mirror] Coarse blockout (simple geometry) supplies motion paths, blocking, camera movement, cuts, lighting changes; map each geometric object to its final subject/prop. Fine blockout: remove path lines, coordinate axes, controllers and camera frustums. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5)
- [Official] Dreamina: attach beat-by-beat frames and mirror them in the prompt; no grid format is specified. A separate Dreamina "Multiframes" tool handles up to 10 reference frames with custom durations (not stated to be tied to Seedance 2.5). — [Dreamina](https://dreamina.capcut.com/seedance/seedance-2-5-prompt)

**Seedance 2.0 (for contrast; do not assume it carries to 2.5)**
- [Host guide] Ceilings: 9 images, 3 videos (15 s combined), 3 audio (15 s combined); output 4-15 s. Recommended 4-5 assets total, each with a distinct job; beyond that the model struggles to prioritise. More than four reference people reduces stability. — [Morphic Seedance 2.0 guide, July 2026](https://morphic.com/resources/how-to/seedance-2-guide)
- [Host guide] Precise timecodes are described as Seedance 2.0's weakest control: a hint, not an instruction; forcing exact durations can worsen output; fix for "timing feels off" is to remove timecodes and reduce shots per clip. — [Morphic](https://morphic.com/resources/how-to/seedance-2-guide)
- [Practitioner] Seedance 2.0 cap described as 12 files (9 images / 3 videos / 3 audio); assign each reference an explicit job or its lighting, framing and pacing bleed into the output; per-second blocks recommended for clips over 8 s (author attributes the 8 s threshold to the official guide's advice on extensions). — [heyuan110, 11 Jul 2026](https://www.heyuan110.com/posts/ai/2026-07-11-seedance-2-prompt-guide/)
- Conflict on 2.0: (snippet) Atlabs claims bracketed ranges like [00:00-00:05] are read as hard cut instructions; MindStudio says 2.0 does not make hard cuts and recommends generating shots separately; Morphic says timecodes are only hints. — [Atlabs](https://www.atlabs.ai/blog/the-ultimate-seedance-2.0-prompting-guide-47-prompts-2026); [MindStudio](https://www.mindstudio.ai/blog/timeline-prompting-seedance-2-cinematic-ai-video); [Morphic](https://morphic.com/resources/how-to/seedance-2-guide)

**Comparable models**
- [Official] Kling VIDEO 3.0: Multi-Shot (model plans cuts, "generally follows" prompt, may collapse to one shot) versus Custom Multi-Shot (user sets shot count and each shot's duration; guide says the model "will strictly follow the prompts"). Total 3-15 s. Elements are built from 2-4 reference images or a character video. Start & End Frames and Start Frame + Element Reference are supported; the guide does not say whether start/end frames combine with multi-shot. — [Kling VIDEO 3.0 user guide](https://kling.ai/quickstart/klingai-video-3-model-user-guide)
- [Official] (snippet) Kling's blog gives a cap of six shots per Custom Multi-Shot generation. — [Kling blog, Director Mode](https://kling.ai/blog/kling-video-3-director-mode-multi-shot-tutorial)
- [Official] (snippet) Google's Veo 3.1 guide: "Ingredients to video" takes up to three reference images; first-and-last-frame generates the transition between two supplied images. — [Google Cloud blog, Oct 2025](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1?authuser=2)
- [Vendor blog] (snippet) Veo 3.1 respects the first frame strongly and treats the last frame as a guide; timestamp segments are followed as instructions but temporal relation between segments must be stated explicitly. — [EachLabs](https://www.eachlabs.ai/blog/veo-3-1-first-and-last-frame-guide); [dev.to developer guide](https://dev.to/akaranjkar08/veo-31-developer-guide-timestamp-prompting-multi-shot-video-and-full-api-june-2026-3l5i)
- [Practitioner] Runway Gen-4 References: up to three reference images per generation (author checked against 2026 vendor docs). — [HackerNoon, F. Houbre, 22 Oct 2026](https://hackernoon.com/ai-video-locations-keep-breaking-continuity-heres-the-reference-sheet-fix)

### Inferences
- For the target workflow (turnaround sheets + location grid + storyboard grid, 15-30 s), Seedance 2.5 is inside the documented envelope, but the relayed official guide leans against two things the workflow does: multi-view collages for subjects, and frames combined in one grid. A conservative rule: keep total distinct subject images at 8 or fewer, give each reference one stated job, and split a sheet into separate images whenever identity or alignment fails.
- The reference list should be scoped per shot in the text ("Shot 3 uses @image2 and @image5 only") since the guide says to select references per scene, not all at once.
- The storyboard grid should be declared as "order and approximate composition only", with reading order stated, and the per-panel content repeated in text.

### Gaps
- I could not open ByteDance's primary Seedance 2.5 prompt guide (Volcano Engine / BytePlus ModelArk); a targeted search did not surface it and both Luma pages failed to load. All "official" 2.5 statements above are via fal.ai and Atlas Cloud, which agree with each other.
- No official statement found on whether labelled multi-angle location grids are a supported reference type in Seedance 2.5; the guide only discusses storyboard grids, keyframes and blockouts.
- No official Sora 2 or Runway help-centre page was retrieved; Sora 2 storyboard claims found were third-party only and conflicting on durations.
- Nothing retrieved for Wan, Vidu or Hailuo/MiniMax specifically beyond a third-party title on MiniMax environment consistency.

## 2. What techniques do practitioners report for keeping a location consistent across cuts, and what evidence is there that they work?

### Takeaway
The consistent practitioner pattern is a small, prop-free location reference set (clean establishing shot, a second angle about 90 degrees off, one landmark close-up) plus one light-direction sentence repeated verbatim, attached as images and not re-described. Evidence is single-production anecdote and vendor scoring; I found no controlled test of 3x3 location grids, floor plans or labelled panels.

### Cited Findings
- [Practitioner] Location sheet contents: clean establishing shot showing full geography; second angle roughly 90 degrees off to constrain reverse and over-the-shoulder shots; one landmark close-up; a one-line light-direction note (source and side). — [HackerNoon, F. Houbre, 22 Oct 2026](https://hackernoon.com/ai-video-locations-keep-breaking-continuity-heres-the-reference-sheet-fix)
- [Practitioner] Keep out of the sheet: mood boards (vibe, not physical facts) and props (crowded sheets make models drop details; props get their own references). — [HackerNoon](https://hackernoon.com/ai-video-locations-keep-breaking-continuity-heres-the-reference-sheet-fix)
- [Practitioner] Failure modes: re-describing the room in text instead of attaching the reference; only one angle captured so the reverse is unconstrained; paraphrasing the light-direction wording between prompts (raises the chance the light flips side). — [HackerNoon](https://hackernoon.com/ai-video-locations-keep-breaking-continuity-heres-the-reference-sheet-fix)
- [Practitioner] Budget reference slots location first, then character, then props; one sheet per distinct location; references do not carry into later separate generations. — [HackerNoon](https://hackernoon.com/ai-video-locations-keep-breaking-continuity-heres-the-reference-sheet-fix)
- [Practitioner] Evidence offered: one tavern scene (wide establishing + later close two-shot from the same reference) where viewers reportedly did not notice a seam. No drift measurement; the tool used for that scene is not named. — [HackerNoon](https://hackernoon.com/ai-video-locations-keep-breaking-continuity-heres-the-reference-sheet-fix)
- [Host guide] Seedance 2.5: Higgsfield says a vague location is the most common cause of drift between cuts, and its prompts pin geography in text (LOCATION section, FIRST FRAME AND BLOCKING section, seating geometry, screen-direction rules such as "never flips", continuity lists, "positive locks"). — [Higgsfield](https://higgsfield.ai/blog/seedance-2-5-prompting-guide)
- [Vendor blog] (snippet) Seedance 2.0: a "locked location block", a fixed chunk of text pasted unchanged into every prompt; test by shooting a second shot in the same location. — [seedance-2.app](https://seedance-2.app/blog/seedance-2-0-multi-shot-storytelling)
- [Vendor blog] (snippet) 3x3 coverage sheet / contact sheet: nine shots of the same scene varied by angle, framing and lens, generated in one image pass; recommended to generate and lock character and location sheets before video production. — [invideo FAQ](https://invideo.io/faq/how-do-you-use-a-coverage-sheet-or-3x3-grid-to-generate/)
- [Vendor blog] (snippet) Counter-view: one creator says a 3x3 grid hurts character consistency because each cell is too low-resolution. — [metacast podcast notes](https://metacast.app/podcast/ai-fire-daily/YfRCG9xp/292-neil-master-ai-filmmaking-using-dzine-ai-3x3-grids-for-stable-characters/sSM2a5Us)
- [Practitioner] Resolution arithmetic: a 1920x1080 sheet in 3x3 yields 640x360 per panel; a 3072x2048 sheet in 3x2 yields 1024x1024 per panel. — [Oakgen, 19 Oct 2026](https://oakgen.ai/blog/ai-storyboard-contact-sheet-to-frames)
- [Official-mirror] Seedance 2.5 coarse blockouts are an official route to spatial staging: simple geometry carries blocking, paths, camera movement and cuts, with each shape mapped to a real subject. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5)
- [Vendor blog] (snippet) A Blender-blockout write-up says Seedance 2.5 treats the blockout as the spatial truth, keeping layout, proportions and camera move while adding materials and lighting; a third-party 2.5 guide says to use the blockout video only for shot order, camera positions, framing, paths and timing and to remove motion paths, axes and frustums so they do not leak. — [portotheme](https://www.portotheme.com/from-blender-blockout-to-final-shot-how-seedance-2-5s-3d-white-model-previz-changes-3d-workflows/); [docs.seedance.tv (third-party)](https://docs.seedance.tv/en/seedance-2-5-prompting-guide)
- [Paper] PrevizWhiz (Autodesk Research, CHI 2026) combines rough 3D blocking with generative restyling; the study found faster iteration but continuity remained an open problem (as summarised by Houbre). — [HackerNoon, 5 Aug 2026](https://hackernoon.com/how-to-storyboard-a-scene-for-ai-video-generation-so-the-shot-actually-matches-the-panel)

### Inferences
- A multi-angle location grid is plausible but at risk on two counts: the 2.5 guide's "separate images beat collages" statement, and per-panel resolution. If a grid is used, fewer larger panels (2x2 or 3x2 at high resolution) is safer than 3x3, and the fallback is the same views as separate images.
- The best-supported location set is 3 views (wide, 90-degree-off, landmark), prop-free, plus a fixed lighting sentence. A 9-panel grid goes beyond what anyone has shown to help.
- 3D blockout video is the only spatial-layout technique with official backing for Seedance 2.5; floor plans have none.

### Gaps
- No source found (official or practitioner) testing top-down floor plans as a reference for Seedance, Kling or Veo. Unverified.
- No source found testing labelled panels in a location grid (e.g. "A: north wall") and whether the model uses or renders the labels.
- No Reddit or X test threads were retrieved; a search aimed at them returned vendor blogs only.
- No controlled comparison (grid vs separate images vs blockout) with measurements exists in what I found.

## 3. When a storyboard or annotated image is used as a reference, what leaks into the output, and how do practitioners prevent it?

### Takeaway
Documented leaks are sketch style (line weight, monochrome shading, drawn proportions), legible text (labels, captions, shot numbers) and previz overlays (path lines, axes, frustums); grids can also be reproduced as the output itself. Prevention is mostly on the reference side (clean panels, text outside the image, strip overlays, or convert sketches to finished-look frames) plus a scoping sentence in the prompt.

### Cited Findings
- [Vendor blog] Seedance 2.0: a hand-drawn storyboard grid leaked line weight, monochrome shading and illustrated proportions into the video; roughly six generations were needed to prompt the sketch look out. Reported fix: convert the sketch grid to photoreal frame grids with an image model first (keeps composition), hand-pick frames, then animate. Single previz test, vendor source. — [invideo FAQ](https://invideo.io/faq/why-does-a-storyboard-sketch-style-bleed-into-ai/)
- [Practitioner] Legible text in a reference frame (labels, captions, shot numbers) may be preserved or distorted in the generated shot, including on walls or props. Fix: no text in the panel image; keep labels in the shot list or metadata. — [HackerNoon, F. Houbre, 5 Aug 2026](https://hackernoon.com/how-to-storyboard-a-scene-for-ai-video-generation-so-the-shot-actually-matches-the-panel)
- [Practitioner] A standard first-frame input treats the whole image, dividers included, as the frame. Crop captions and borders that sit outside the picture and check for leftover divider lines; text painted over the subject cannot be cropped out, so recreate that frame; keep dialogue and notes in a separate manifest. Recreation prompt wording: a single scene without grid borders, captions, arrows or additional panels. — [Oakgen, 19 Oct 2026](https://oakgen.ai/blog/ai-storyboard-contact-sheet-to-frames)
- [Official-mirror] Seedance 2.5 storyboard grids should be clean line art or simple diagrams with minimal text labels, and the example prompt tells the model not to copy the sketch style or text labels. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5); [Atlas Cloud](https://www.atlascloud.ai/blog/guides/how-to-write-seedance-2.5-prompts)
- [Official-mirror] Seedance 2.5 blockouts: remove path lines, coordinate axes, controllers and camera frustums from fine blockouts; in coarse blockouts avoid arms or wings unless the action is complete (stiff motion, structural misreads); Atlas Cloud's example says not to use the gray geometry or empty scene. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5); [Atlas Cloud](https://www.atlascloud.ai/blog/guides/how-to-write-seedance-2.5-prompts)
- [Official-mirror] Scoping rule for extra images in a first/last-frame setup: other images supply only their named attributes and must not change the first or last composition. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5)
- [Host guide] Seedance 2.0: unwanted subtitles or watermark are fixed by constraint lines and stripping text from references. — [Morphic](https://morphic.com/resources/how-to/seedance-2-guide)
- [Practitioner] Seedance 2.0: a reference with no assigned job bleeds its lighting, framing and pacing. — [heyuan110](https://www.heyuan110.com/posts/ai/2026-07-11-seedance-2-prompt-guide/)
- [Host guide] Seedance 2.5 prompts scope references by attribute: "identity and wardrobe locked to the reference", "ignore the reference backdrop, keep only the subject". — [Higgsfield](https://higgsfield.ai/blog/seedance-2-5-prompting-guide)
- [Vendor blog] Arrows: invideo claims arrow-annotated storyboard grids give the highest camera-move accuracy (self-scored 9.5/10 vs 4/10 for text only), but in its pipeline an agent reads the arrows and converts them to text prompts for Seedance 2.0; the page does not say arrows are fed to the video model or whether they render. No methodology given. — [invideo FAQ](https://invideo.io/faq/are-visual-arrow-annotations-more-accurate-than-text/)

### Inferences
- Arrows and numbers drawn inside panels are the same class of risk as labels and path lines, both of which official guidance says to minimise or remove. Rule: panels carry only picture content; motion direction, shot numbers and timing live in the text prompt. If labels are needed to index panels, put them in the gutter/margin, small, and tell the model the reading order instead of relying on the labels.
- A storyboard in the final look (or at least neutral clean line art) is safer than a rough sketch; if rough, add a scoping sentence: "@imageN is a storyboard: use it for shot order and approximate composition only; do not reproduce its drawing style, panel borders, grid layout or any text."
- A sheet with several views is also a "grid may become the output" and "multi-view read as multiple people" risk (see Q4), so the same scoping wording applies to turnarounds.

### Gaps
- No documented case found of arrows specifically being rendered in output for any named model; the risk is inferred from text-label and overlay leakage.
- No test found of colour-coded blockouts as stills (as opposed to blockout video) or of annotations placed outside the image area versus inside it.
- No Seedance 2.5-specific report of panel borders appearing in output; the border evidence is from first-frame workflows in general.

## 4. What causes duplicated props or characters and objects appearing before their cue, and what fixes are reported?

### Takeaway
Duplicate characters are attributed (for Seedance 2.0) to multi-view character sheets being read as several people; early-appearing elements are acknowledged in the Seedance 2.5 guide only for backward extension, where the fix is naming what must not appear yet and defining an explicit state. Fixes that recur: one reference = one named subject, separate unheld prop references, explicit start state and end state per stage, count locks, and a short closing constraint; negatives are described as constraints, not guarantees.

### Cited Findings
- [Host guide] Seedance 2.0 "twins" bug: two copies of the same character in frame, attributed to multi-view character sheets (the model can read several views as different people). Fixes: use single-person reference photos (one face headshot + one full-body), name each character and pair the name with its image tag, and close with a line forbidding duplicate characters/twin effect. Multiple angles are considered fine for products and objects. — [Morphic, July 2026](https://morphic.com/resources/how-to/seedance-2-guide)
- [Host guide] Seedance 2.0: do not composite face, pose, outfit and detail crops into one image; the face gets too few pixels to hold identity. — [Morphic](https://morphic.com/resources/how-to/seedance-2-guide)
- [Official-mirror] Seedance 2.5: for more than five subjects needing multiple views, use a separate image per view. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5)
- [Official-mirror] Seedance 2.5 early-appearance failure (documented for backward extension): later elements get introduced early; fix is to name the materials that must not appear until after the source video begins and define the first frame as the explicit end state. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5); [Atlas Cloud](https://www.atlascloud.ai/blog/guides/how-to-write-seedance-2.5-prompts)
- [Official-mirror] Seedance 2.5: each stage should have an initial state, one primary state change and a visible end state. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5)
- [Host guide] Seedance 2.5 count and state locks used in Higgsfield prompts: "exactly four members", seating geometry, a FIRST FRAME AND BLOCKING section pinning start positions, wardrobe/continuity lists, "positive locks" listing what must not change. — [Higgsfield](https://higgsfield.ai/blog/seedance-2-5-prompting-guide)
- [Practitioner] Props: generate the prop alone, unheld, from 2-3 angles; keep character and prop sheets separate and combine only in the shot prompt; putting character and prop in one reference image makes the grip get re-guessed each angle. Make a new sheet for each prop state change (lit/unlit, intact/damaged). Keep the prop's descriptor wording identical in every prompt. Evidence: one production where a medallion had three different engravings across three generations until a separate flat-lit prop sheet was attached. — [HackerNoon, F. Houbre, 21 Sep 2026](https://hackernoon.com/how-to-keep-ai-generated-props-consistent-shot-to-shot)
- [Vendor blog] Seedance 2.5 hand-object advice: plan contact as states (starting contact, movement, support, release); start with one hand, one object, one visible action; if the pickup is not essential, start already holding; if the reach keeps failing, prepare a held-state reference and test the lift separately. Example closing constraint: no rotation, release, extra hand, or newly appearing object. The page calls negatives "a constraint, not a repair guarantee" and its prompts are untested starting points. — [seedance2video.io, 15 Sep 2026](https://seedance2video.io/blog/seedance-2-5-hand-object-interaction-prompts)
- [Vendor blog] Hidden or occluded intervals make object changes harder to control; shorten them or keep the object visible. — [seedance2video.io](https://seedance2video.io/blog/seedance-2-5-hand-object-interaction-prompts)
- [Vendor blog] (snippet) Kling 4.0: a person or prop returning from overlap with the wrong identity or location is listed as a known failure; negative lists include duplicate items. — [Atlas Cloud, Kling 4.0 physics bugs](https://www.atlascloud.ai/blog/tips/kling-4.0-ai-video-physics-bugs-and-motion-deformation)
- [Official-mirror] Restating in text what a reference already shows can conflict with the reference; state only which attributes to inherit. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5)

### Inferences
- Likely mechanisms for "character already holds the object before the pickup" in the target workflow, from the above: (a) a reference image or storyboard panel shows the held state, and references act globally unless scoped; (b) a combined character+prop sheet; (c) the same prop visible in both the location sheet and a prop/character sheet, giving two instances; (d) later-shot content bleeding earlier, the same class as the documented backward-extension leak. None of these is confirmed by a source as the cause in single-generation multi-shot; they are consistent with the documented behaviours.
- Rules that follow: keep the prop out of the location sheet and off the character sheet; one unheld prop reference; state per shot where the prop is at start and end ("Shot 1 start: both hands empty, the cup stands on the table. End: unchanged. Shot 3 end: cup in her right hand"); add a count lock ("exactly one cup exists in the scene throughout"); describe pre-cue absence as a positive visible state (empty hands, object resting at a named place) and reserve a brief "must not appear before Shot N" line, as the 2.5 guide does for extension.
- Storyboard panels showing later states are a leak source for early appearance; scope the storyboard to order/composition and consider not drawing the prop in panels before its cue.
- Turnaround sheets are a known duplicate-character risk on Seedance 2.0; on 2.5 the guide still prefers separate view images. If twins appear, switch that character to one headshot + one full-body image before changing the prompt.

### Gaps
- No source found that directly documents "object in hand before its pickup cue" in a single multi-shot generation for Seedance 2.5, Kling, Veo or Sora, nor a tested fix for it.
- "Describing absence positively" and "object count locks" appear in host-guide prompts but I found no test showing they reduce duplicates.
- The twins/turnaround finding is for Seedance 2.0; not verified for 2.5.

## 5. How many events can a shot of N seconds hold, what is the minimum reliable shot length, and how well are stated cut times respected?

### Takeaway
Official-line guidance for Seedance 2.5 is one primary state change per stage/shot, no action-frequency demands, and timestamps as budgets that are not frame-accurate; nobody publishes measured cut-timing accuracy. Conservative defaults in official material are 5-8 s beats, while Higgsfield publishes 2.5 prompts averaging 1.25-2 s per shot, so short shots are possible but unquantified.

### Cited Findings
- [Official-mirror] Seedance 2.5: give each stage only one primary state change; each storyboard shot example has one primary action; too little content in a range gives the model freedom, too much causes excessive cutting or omitted events; do not demand frequencies such as three actions in one second. Example ranges are 5 s blocks. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5)
- [Official-mirror] Timestamps are not frame-accurate edit points; exact text, formulas and frame-level timing cannot be guaranteed and belong in post. Video-edit output can differ from input duration by about 0.3 s. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5)
- [Official] Dreamina default: about 6-8 s per beat with 3-4 s for the resolution; "rushed action" is fixed by removing secondary actions or lengthening the beat; one camera move per shot. — [Dreamina](https://dreamina.capcut.com/seedance/seedance-2-5-prompt)
- [Host guide] Higgsfield Seedance 2.5 examples: 5 segments/4 hard cuts in 15 s (segments about 1.4-4.2 s); 9 shots in 15 s; 5 segments in 20 s with cuts at 4.0, 8.0, 10.5, 16.5 s; 17 shots/16 cuts in 30 s (under 2 s average); 24 beats averaging about 1.25 s cut to 152 BPM; 8 shots in 30 s. Each shot has a shot type plus one or two sentences of action. The page says each category was tested several times but reports no adherence figures. — [Higgsfield](https://higgsfield.ai/blog/seedance-2-5-prompting-guide)
- [Host guide] Higgsfield editing rule in its fast-cut prompt: cuts land on movement, not on a still pose. — [Higgsfield](https://higgsfield.ai/blog/seedance-2-5-prompting-guide)
- [Host guide] Seedance 2.0: timecodes are hints; if pacing matters use fewer shots per clip; one camera move per shot. — [Morphic](https://morphic.com/resources/how-to/seedance-2-guide)
- [Vendor blog] Seedance 2.0 (untested advice): 3-4 timestamps for 10 s, 2-3 for 5 s; each beat = one camera position, one action, one atmospheric detail; overloaded timestamps get blended or skipped. — [MindStudio](https://www.mindstudio.ai/blog/timeline-prompting-seedance-2-cinematic-ai-video)
- [Vendor blog] (snippet) Seedance 2.0: multi-shot caps at four cuts in a 15 s window, example split 4/4/3/4 s. — [Martini](https://martini.art/en/how-to/create-multi-shot-video/seedance-2)
- [Practitioner] Seedance 2.0: instruction adherence decays with prompt position (a prompt with eight requirements may honour four or five); three locations in a 5 s clip produce smeared morphing; stacked camera instructions cause jitter or mid-clip direction changes. Experience-based, no sample size. — [heyuan110](https://www.heyuan110.com/posts/ai/2026-07-11-seedance-2-prompt-guide/)
- [Official] Kling 3.0 Custom Multi-Shot is the one documented case where per-shot durations are a UI parameter the model is said to follow strictly; (snippet) cap of six shots in 3-15 s. — [Kling guide](https://kling.ai/quickstart/klingai-video-3-model-user-guide); [Kling blog](https://kling.ai/blog/kling-video-3-director-mode-multi-shot-tutorial)

### Inferences
- Budget rule that fits all sources: one primary action (one state change) per shot, one camera move per shot, plus at most a secondary detail; for a shot that must contain a pickup or handoff give it its own shot of 3 s or more and put 1 s precision only on that moment.
- Expect stated cut times to land approximately; plan to trim in the edit. Make ranges consecutive, non-overlapping and summing exactly to the generation length, and state the shot count and cut count up front (Dreamina and Higgsfield both do this).
- 15-30 s with 6-10 shots sits between the conservative official examples and Higgsfield's aggressive ones; more cuts raise the load on late-prompt adherence, so put the hardest shots early or split into two generations.

### Gaps
- No measured data anywhere on cut-time adherence (seconds of error) for Seedance 2.0/2.5, Kling, Veo or Sora.
- No stated minimum reliable shot length from any official source; the 1.25-2 s figures are example prompts, not reliability claims.
- Whether Seedance 2.5 produces true hard cuts at each stated boundary, versus fast transitions, is not documented in what I retrieved.

## 6. What workflows exist for first/last-frame or keyframe chaining and for storyboard-to-video, and how do they compare with a single multi-reference generation?

### Takeaway
Three families exist: (a) one multi-reference generation with staged/timestamped text; (b) keyframe or first/last-frame anchored generation, in Seedance 2.5 available inside the same omni mode; (c) per-shot generation from sliced storyboard panels, chained by end/start state and assembled in an editor. Sources agree anchoring by images gives tighter composition and state control, and single generations give better cross-shot coherence with less seam work, but no source offers a measured comparison.

### Cited Findings
- [Official-mirror] Seedance 2.5 first/last frame works inside multimodal reference mode: declare in the first lines that @Image 1 is the first frame and @Image 2 the last; aspect ratio locks to the first image; use the same ratio for both or the last may stretch; describe each anchor separately; describe one continuous action between them. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5)
- [Official-mirror] Seedance 2.5 multi-keyframe: ordered independent images, each with a described state; controls order and key states only. Extension: state the boundary state then the new action; boundary frames connect naturally but are not pixel-identical. — [fal.ai](https://fal.ai/learn/devs/how-to-use-seedance-2-5)
- [Official] Dreamina recommends supplying start and end frames together so a 30 s generation does not drift compositionally. — [Dreamina](https://dreamina.capcut.com/seedance/seedance-2-5-prompt)
- [Host guide] Seedance 2.0 chaining costs: keep extensions short (5-8 s); joins can jump (suggested trim about 6 frames from the outgoing clip and 1 from the incoming); quality decays with each chained extension. — [Morphic](https://morphic.com/resources/how-to/seedance-2-guide)
- [Practitioner] Seedance 2.0: generate an anchor shot first, then pass it back as a video reference for later shots. — [heyuan110](https://www.heyuan110.com/posts/ai/2026-07-11-seedance-2-prompt-guide/)
- [Practitioner] Storyboard-to-video per shot: plan beats, lock character/world references, generate the whole board in one pass for inter-panel consistency, freeze and version approved panels, then run image-to-video or start/end-frame from the frozen panel so the model reads pixels, not a re-description. Boards checked only panel-by-panel drifted (torch colour and height, hairline) before any video was made. — [HackerNoon, 5 Aug 2026](https://hackernoon.com/how-to-storyboard-a-scene-for-ai-video-generation-so-the-shot-actually-matches-the-panel)
- [Practitioner] Slice the grid: work from the original file, compute true panel size, crop captions/borders, export native-size PNG, upscale or recreate weak panels, fix stills before spending video credits, check each clip against its still and its neighbours. Before joining split clips, end and start states must match. — [Oakgen](https://oakgen.ai/blog/ai-storyboard-contact-sheet-to-frames); [seedance2video.io](https://seedance2video.io/blog/seedance-2-5-hand-object-interaction-prompts)
- [Vendor blog] Self-scored comparison on Seedance 2.0 (no methodology): text only 4/10 accuracy; text + one locked reference frame 6/10; text + hand sketches 7/10; curated storyboard image grid 8.5/10; arrow-annotated grid 9.5/10 at much higher cost. — [invideo FAQ](https://invideo.io/faq/are-visual-arrow-annotations-more-accurate-than-text/)
- [Vendor blog] Seedance 2.0: for true separate shots, generate each and merge in post. — [MindStudio](https://www.mindstudio.ai/blog/timeline-prompting-seedance-2-cinematic-ai-video)
- [Official] Kling 3.0 offers Start & End Frames and Start Frame + Element Reference alongside Custom Multi-Shot. — [Kling guide](https://kling.ai/quickstart/klingai-video-3-model-user-guide)
- [Official] (snippet) Veo 3.1: first-and-last-frame transition and up to three "ingredient" references. — [Google Cloud blog](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1?authuser=2)
- [Paper] STAGE (arXiv 2512.12372, CVPR 2026) predicts a storyboard of start-end frame pairs per shot instead of sparse keyframes, with a multi-shot memory pack for entity consistency; it argues sparse-keyframe pipelines often fail cross-shot consistency and that end-to-end multi-shot is computationally heavy. Abstract-level only; no baselines or numbers read. — [arXiv](https://arxiv.org/abs/2512.12372)
- [Paper] (snippet) StoryMem (arXiv 2512.19539) injects explicit visual memory into single-shot video diffusion to enforce cross-shot consistency. — [arXiv](https://arxiv.org/pdf/2512.19539)

### Inferences
- For the target workflow, Seedance 2.5 allows a hybrid inside one omni generation: declare a first frame (and optionally a last frame) as separate images to pin the opening state, then use sheets for identity and location. A pinned first frame is the most direct documented control over start state (who holds what, where things are).
- The research direction (start-end frame pair per shot) matches the official "initial state / primary event / end state" text structure: state both boundary states per shot even when no image anchors them.
- Escalation ladder when a single generation fails: (1) scope references per shot and add start/end states; (2) replace the storyboard grid with ordered separate keyframe images; (3) add first/last frame; (4) split into two generations at a cut with matching end/start state, or generate an anchor shot and feed it back as a video reference.
- Cost of chaining: seams, per-extension quality decay and manual assembly; cost of the single generation: approximate cut timing and weaker per-shot composition control.

### Gaps
- No measured or even side-by-side comparison of single multi-reference generation versus keyframe chaining for continuity on Seedance 2.5 or any comparable model.
- Whether storyboard grid + first frame + multi-keyframes can all be combined reliably in one Seedance 2.5 call is not stated in what I retrieved.
- Sora 2 storyboard, Runway, Wan, Vidu and Hailuo workflows were not covered by any primary source in this pass.
