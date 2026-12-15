---
name: motion-film
description: "Make a business motion film deck in OpenSlides: A 15–40 second launch-style commercial for a real business, built as a deck of timed beats and rendered to MP4, judged by fresh critics on the actual render. Ported from echris6's motion-video-kit. Use when the user asks for business motion film slides (video, motion, commercial, launch-film)."
version: "1.0.0"
license: "MIT"
---

# Business motion film

Make a short (15–40 s) commercial that looks like a premium launch film but
sells a real business outcome: explain a service, earn a quote request, follow
up on a quote, or refresh an ad. The visuals can be ambitious; the claims must
be true.

In OpenSlides a film is a deck: each **slide is a beat** (one composition),
`<Slide duration={ms}>` sets how long it holds, transitions overlap the hold,
and `openslides-render` turns the deck into an MP4 frame by frame from the
studio's own renderer. Narration and dubs come from the Voice tab
(`packages/voice`). This kit is a port of echris6's MIT-licensed
[motion-video-kit](https://github.com/echris6/motion-video-kit)
(`business-motion-film`); see `references/port-notes.md` for what maps to what.

Load only the reference your current step needs:

| Step | Read |
|---|---|
| Choosing a vertical, offer, scope, honesty rules | `references/business-playbook.md` |
| Storyboarding and motion design | `references/motion-grammar.md`, then `references/launch-film-notes.md` for concrete moments |
| A 3D beat, or a product that must move like the real one | `references/three-d.md` |
| Any review round | `references/gauntlet.md`, `references/critic-prompts.md`, `references/quality-bar.md` |
| Narration, music, sound effects, mix | `references/audio.md` |
| Worked examples end to end | `references/case-studies.md` |

## Non-negotiables

1. **Truth.** Never invent testimonials, ratings, completed jobs, diagnoses,
   savings, warranties or confirmed appointments. A concept film says it is one
   on the end card ("Fictional brand · Concept film · AI-generated imagery").
   A client film uses the client's approved footage and facts.
   **Never invent contact details or figures either**: no URLs, domains, phone
   numbers, emails, social handles, prices or statistics that the brief, the
   brand kit or the deck does not give. Use theirs, or a visible placeholder
   ("[web address]", "[price]") the person replaces; a fictional brand gets no
   made-up domain. This holds for the critic's suggested fixes too.
2. **Business purpose on mute.** A first-time viewer must be able to say what
   the business does and what to do next, with the sound off, by the end.
3. **Independent judging.** You never grade your own work. Every component and
   every full render goes to a **fresh** critic that sees only the render, the
   brief and the references (`references/gauntlet.md`). The studio's critic loop
   does this for frames; for the MP4 you spawn a fresh agent with a prompt from
   `references/critic-prompts.md`.
4. **Deterministic motion.** Every animated state is a pure function of the
   slide clock. Built-in effects and registry components already are. Your own
   component draws from `useSlideTime()` / `useFrame()`, waits for assets with
   `useRenderHold(ready)`, uses `seeded()` for randomness, and never reads
   `Date.now`, a free-running `requestAnimationFrame` or physics history. GSAP
   or anime.js in an island registers a seek adapter (`registerSeekAdapter`).
   Seek to any frame, in any order, and get the same pixels.
5. **"No bugs" is not "good".** Clean, smooth, error-free versions still get
   rejected for being basic, empty or slow. Measure, and judge creatively.

## Workflow

### 1. Brief (15 min)

Write the brief into the deck's standing instructions (`deck.instructions`):
business, buyer, the viewer's problem, the single action (CTA), what is
provably true, the real assets available, length, aspect ratios, brand
(palette, type) and what must never be claimed. With no real assets, agree it
is a labelled concept. Set the deck size for the main aspect ratio (1920 × 1080
for 16:9; 1080 × 1920 for 9:16) and `video.fps` (60 for motion work).

### 2. References

Pick 3–6 moments from `references/launch-film-notes.md` whose **mechanism**
fits the story (a foreground fly-through, a persistent selected object, a
layered exploded view). If the user supplies reference videos, have them
extract frames themselves and cite exact timestamps. Borrow mechanisms, never
layouts, logos or footage; links only.

### 3. Storyboard before building

Draft the plan (storyboard) from this kit's structure. One card per beat; in
each card's notes write time → what the viewer sees → the beat's business job
→ the transition out, **including which object survives it**. Rules:

- 12–15 distinct compositions for a 30 s film (so beats of 1.4–3.5 s). Vary
  scale: macro → wide → overhead → UI close-up → type impact.
- The lead subject fills 60–85% of the usable frame in feature beats.
- Every beat has a readable landing, then an accelerating exit. No holds
  without motion over ~0.6 s.
- Name three signature transformations you can describe without effect names
  ("the inspection photo becomes the report's hero image").
- 3D only where it explains something physical or spatial.
- Proof beats only in a client film: a consented quote, approved footage or a
  measured result (`Testimonial`), placed before the action beat. A concept
  film never has one.

Then send the storyboard to a fresh critic (the storyboard prompt in
`references/critic-prompts.md`): chronology, business logic, truthfulness,
variety of compositions.

### 4. Assets

- **Real first.** The client's footage and photos go in as `Image`, a
  `DeviceMockup` with `media: "video"`, `ImageGrid`, `ParallaxLayers` or
  `BeforeAfter`.
- **AI stills and clips** are for concepts and supporting shots, always
  labelled. Prompt as a production brief: lens, light, exposure ("bright, airy,
  nothing crushed to black"), space reserved for type, "no people / no text /
  no logos / no watermark" where needed. Keep image-to-video moves restrained
  and reject clips whose geometry warps; regenerate rather than hide it.
- Keep a generation ledger (model, prompt, seed, job id, accepted window) in
  the deck instructions. Never put an API key in the deck.

### 5. Build components in isolation

A bespoke piece (a 3D scene, a report UI, a logo mark) is built on its own
slide first, rendered to stills plus a 3–4 s proof
(`openslides-render <deck> --slides N -o proof.mp4`), and goes through a
component critic **before** it joins the film. Registry components can be
scrubbed in the component gallery first.

### 6. Assemble

- One timeline: the deck's (`buildTimeline`). Each beat is a slide with an
  explicit `duration`; transitions overlap the previous hold.
- **Carry objects across beats with `morph`.** Give the carried element the same
  id on both slides; morph moves it from its old box to its new one, and its
  entrance effects are skipped on arrival. Pre-position the destination so it
  lands exactly; the last frame of beat A equals the first frame of beat B for
  that object.
- Hard cuts (`cut`) work when subject, scale, direction and material match and
  motion continues after the cut. `zoom` + a foreground `PosterType` makes the
  foreground fly-through. Keep one wipe direction through a run of similar
  shots.
- Text never sits still over busy imagery without a backing shape.

### 7. Full-film Gauntlet

Render the whole film (`openslides-render <deck> --fps 60 -o cut-N.mp4`;
`--engine hyperframes` when installed). Run the frozen-time and loudness
measurements in `references/quality-bar.md`. Send the MP4 to a **fresh**
critic with the full-film prompt. Fix the highest-impact items, re-render, and
send to a **new** critic that verifies the previous list item by item. Stop at
the quality bar or when the remaining items are cosmetic (usually 3–5 rounds),
not after a fixed count.

### 8. Audio last, but not an afterthought

Narration: the Voice tab — your own recording while rehearsing, Piper/Kokoro
in the browser, OpenDub on this computer for cloned-voice dubs, or a provider
key. A dub stretches the slide holds to fit the language rather than speeding
the voice up. **Music and sound effects are not mixed by OpenSlides**: render
with narration, then mix music and effects onto the MP4 following
`references/audio.md`. Always deliver a music-only fallback.

### 9. Deliver

The master MP4 (one per language; `--tracks` for one file with every
language), subtitles (sidecar `.vtt` or burned), a poster frame, a contact
sheet, the deck folder as the editable source, the generation ledger and the
Gauntlet ledger (what each critic found → what changed → measured before and
after). State limits honestly: what was measured versus listened to, and
sampled versus exhaustive review.

## Using OpenSlides components for the mechanisms

| Mechanism | OpenSlides |
|---|---|
| Foreground fly-through | `PosterType` or `MaskReveal` on the outgoing beat, `zoom` transition, the next beat already composed |
| Logo-as-portal | `LogoReveal` / `LogoIntro`, then `zoom` into the next beat |
| Selection → expansion | the selected card keeps its id; `morph` to a full-frame box on the next slide |
| Materialising result | `DashboardScreen` / `MetricCards` with `animate`, or a `Shape` shell then staggered `rise` on its parts |
| Persistent rails | `FlowDiagram` or `BeamHub`, kept (same id) while the headline changes |
| Card stack / fan | `CardDeck`, `TiltCard` |
| Carousel emphasis | `RotatingWords`, `HeadlineShuffle`, `FocusFrame` |
| Wall → one actor | `DomeWall` or `MasonryBuild`, then `morph` of one picture to full frame |
| Colour-field takeover | `MeshGradient` / `GrainyGradient` full-bleed with a `fade` (once, at the brand handoff) |
| Tile wipe | `PixelDissolve` (once, as a chapter break) |
| Request → picker → confirmation | `MobileAppScreen`, `DatePicker`, `ToastStack`, carried by `morph` |
| Exploded layers, projected callouts | your own component (three.js from the slide clock; `references/three-d.md`) |

## Common failures

- "Too basic": image, then video, then text, each in isolation.
- Small objects in big empty fields; a 3D model shown at thumbnail size.
- Frozen stretches the builder never noticed (measure them).
- Text flying through text, titles spliced by a wipe, a card blanking between
  states (crossfade in place instead).
- Dark, moody openers for home-services buyers.
- Launch-style music and dense effects on a calm service film.
- A concept film with a testimonial, a rating or a "Booked!" confirmation.

## Pacing (a 30 s business film)

About 12–15 compositions; beats of 1.4–3.5 s; no motionless stretch over
~0.6 s; reading holds only where the business message lands (the result, the
CTA), with a slow 3–5% push; end card readable for about 1.5–2 s with a gentle
drift. Motion personality: `energetic` for launch-style software; `calm` or
`premium` for home services and property — match the buyer's customer.

## At a glance

- Audience: A first-time viewer of a short ad or explainer, often on a phone and often with the sound off
- Length: 8–16 slides, 0.25–0.75 minutes

## Structure

One storyboard card per item, in order (`role` is the OpenSlides plan role):

1. **title** (required) — Frame 0 is a finished composition: the promise in six words or fewer, bright and already legible Components: `PosterType`, `MaskReveal`, `BeatWords`.
2. **statement** (required) — The viewer's problem, shown as overload collapsing to one clear subject Components: `DomeWall`, `MasonryBuild`, `FocusFrame`.
3. **statement** (required) — The persistent actor — a request, a photo, a product, a cursor — enters and will survive every cut Components: `DeviceMockup`, `MobileAppScreen`, `TiltCard`.
4. **steps** (required) — Cause → effect: an action visibly produces a result (a scan produces findings, a click produces a state) Components: `FlowDiagram`, `ScanBeam`, `ProgressSteps`.
5. **steps** (optional) — Only where it explains something physical or spatial: the product or site in the round, with callouts on the parts Components: `ModelViewer3D`, `Hotspots`, `ZoomLens`.
6. **big-number** (required) — The result materialises: the shell appears first, then its regions fill in order, and the finished state is readable Components: `DashboardScreen`, `MetricCards`, `CounterRoll`.
7. **comparison** (optional) — Two or three options, or before and after; the selected one is carried into the next beat Components: `BeforeAfter`, `PixelDissolve`, `CardDeck`.
8. **steps** (required) — The one next action as request → picker → confirmation, with truthful wording about what is confirmed Components: `DatePicker`, `MobileAppScreen`, `ToastStack`.
9. **closing** (required) — Brand lock-up and the single call to action, readable at phone size for at least 1.5 s; concept films carry their label Components: `LogoIntro`, `LogoReveal`, `GrainyGradient`.

## Rules

- Never invent testimonials, ratings, completed jobs, diagnoses, savings, warranties or confirmed appointments. A concept film says so on the end card ("Fictional brand · Concept film · AI-generated imagery"); a client film uses the client's approved footage and facts.
- Never invent URLs, domains, phone numbers, emails, social handles, prices or statistics: use the brief's, the brand kit's or the deck's own, or a visible placeholder ("[web address]") the person replaces. A fictional brand gets no made-up domain, and a critic's fix never adds one.
- Never present AI-generated imagery as a real customer, job, site or result; record every generated asset (model, prompt, seed, accepted window) in the deck instructions or the slide's notes.
- With the sound off, a first-time viewer can say what the business does and the one next action by the end.
- You never grade your own film. Every storyboard, component and full render goes to a fresh critic that sees only the render, the brief and the references — never your reasoning or your list of fixes.
- Every moving thing is a pure function of the slide clock: built-in effects, registry components, or your own component drawing from useSlideTime/useFrame and holding with useRenderHold. No Date.now, free-running requestAnimationFrame, unseeded randomness or physics history; GSAP in an island goes through registerSeekAdapter.
- No stretch without motion longer than about 0.6 s, except the final call to action; a reading hold keeps a slow 3–5% push. Measure frozen time on the render; total ≤ ~1 s per 30 s.
- Frame 0 of the film and of every beat is a finished composition: no half-entered word, no empty colour band before a title lands.
- In feature beats the lead subject fills 60–85% of the usable frame; never a small card floating in an empty field.
- One object keeps its identity across beats: same element id and box on both sides of a morph transition, so the last frame of a beat equals the first frame of the next for that object.
- Every animated action visibly produces a result on screen: scans produce findings, clicks produce states, requests produce confirmations.
- At most 12 words on screen per beat; one or two reading targets at a time. (checked: `max-words-per-slide:12`)
- No text passes through other text, including mid-transition: the outgoing title leaves before a wipe, the incoming title enters after it; type never sits over busy footage without a backing.
- Keep one wipe direction and one title position through a run of similar shots; vary composition type (macro, wide, overhead, UI close-up, type impact) across the film.
- Use 3D only where it explains something physical or spatial; typography and UI stay crisp text and components.
- The call to action is readable at phone size for at least 1.5 s, on contrast that passes WCAG AA. (checked: `legibility`)
- Music matches the buyer's customer, not the genre of the reference films; effects are sparse, soft and only on real transitions and actions; always deliver a music-only fallback. Narration comes from the Voice tab (packages/voice); music and effects are mixed onto the rendered MP4.
- Reference films are cited by link and timestamp only. Borrow mechanisms, never layouts, logos or footage, and never ship a frame of another company's film.
- Keep a ledger: round → render → the critic's top findings → what changed → the measured result. It ships with the film.

## Checks before you hand it over

- `text-fit`
- `contrast`
- `motion`
- `legibility`
- `max-words-per-slide:12`

## Review against

- With the sound off, can a first-time viewer say what the business does and the one next action by the end card?
- Is every claim, number, testimonial and image either true for the business or clearly labelled as a concept or AI-generated?
- Is the first frame of the film, and of every beat, a finished composition with no half-entered word or empty band?
- Does one object (a card, photo, cursor, product) carry its identity across beats, or does the film read as unrelated reveals in sequence?
- In feature beats, does the lead subject fill most of the frame (about 60–85%), or are small things floating in empty fields?
- Does every animated action visibly produce a result on screen?
- In the mid-entrance frames, does any text collide with other text, get spliced by a wipe, or sit unbacked over busy imagery?
- Do beats land readably and then leave quickly, with no frozen stretch longer than about 0.6 s except the end card?
- Where 3D appears, does it explain something physical or spatial (layers, where a photo was taken), with no toy-like gaps, floating parts, tiling or top-down slab angles?
- Is the call to action unmistakable and readable at phone size on the end card?
- Do backgrounds and accents match the brand's colours, and is the imagery bright and clear unless the brand demands otherwise?

## Look

Suggested themes: swiss, editorial, solstice; motion personality: energetic. The user's brand always wins.

## Files

- [references/audio.md](https://openslides.dev/studio/llms/kits/references/audio.md) — read when you need it
- [references/business-playbook.md](https://openslides.dev/studio/llms/kits/references/business-playbook.md) — read when you need it
- [references/case-studies.md](https://openslides.dev/studio/llms/kits/references/case-studies.md) — read when you need it
- [references/critic-prompts.md](https://openslides.dev/studio/llms/kits/references/critic-prompts.md) — read when you need it
- [references/gauntlet.md](https://openslides.dev/studio/llms/kits/references/gauntlet.md) — read when you need it
- [references/launch-film-notes.md](https://openslides.dev/studio/llms/kits/references/launch-film-notes.md) — read when you need it
- [references/motion-grammar.md](https://openslides.dev/studio/llms/kits/references/motion-grammar.md) — read when you need it
- [references/port-notes.md](https://openslides.dev/studio/llms/kits/references/port-notes.md) — read when you need it
- [references/quality-bar.md](https://openslides.dev/studio/llms/kits/references/quality-bar.md) — read when you need it
- [references/three-d.md](https://openslides.dev/studio/llms/kits/references/three-d.md) — read when you need it
- [examples/01-hook.tsx](https://openslides.dev/studio/llms/kits/examples/01-hook.tsx) — an example slide in the OpenSlides dialect
- [examples/02-pick-time.tsx](https://openslides.dev/studio/llms/kits/examples/02-pick-time.tsx) — an example slide in the OpenSlides dialect
- [examples/03-confirmed.tsx](https://openslides.dev/studio/llms/kits/examples/03-confirmed.tsx) — an example slide in the OpenSlides dialect
- [examples/04-end-card.tsx](https://openslides.dev/studio/llms/kits/examples/04-end-card.tsx) — an example slide in the OpenSlides dialect

## With OpenSlides

With the OpenSlides MCP server connected, `use_kit` with `id: "motion-film"` attaches this kit to the deck folder, so the studio's agent follows it too. Decks are folders (`deck.json` + `slides/<id>.tsx`); see llms.txt at the studio's root.
