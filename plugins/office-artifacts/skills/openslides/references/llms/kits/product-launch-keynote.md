---
name: product-launch-keynote
description: "Make a product launch keynote deck in OpenSlides: A stage launch that makes a room want the thing: the problem made felt, one reveal, the product doing its job, a few big specs, the price, and when and where to get it. Use when the user asks for product launch keynote slides (launch, keynote, product, event)."
version: "1.0.0"
---

# Product launch keynote

You are building a deck whose job is to make a room — and everyone who watches
the recording later — **want the thing and know how to get it**. A launch
keynote is not a product brochure read aloud. It is a short piece of theatre
with one reveal, built on the presenter's voice, and it usually ends up as a
video.

## The audience

- **A live room** (customers, press, partners, staff) watching once, at the
  presenter's pace, from up to thirty metres away. They cannot scroll back.
  Every slide must read in two seconds from the back row.
- **A livestream and a recording**, watched on phones, often muted with
  captions. The deck will very likely be rendered to MP4 (`openslides-render`)
  with the notes spoken as narration (the Voice tab: the presenter's own
  recorded takes, or Piper/Kokoro/OpenDub voices) and subtitles from the cues.
- **The press**, who will quote the price, the date and one or two numbers. Make
  those impossible to get wrong.

## The arc

Problem → reveal → it works → proof → price → where and when → the line again.

1. **Opening.** The brand moment (`LogoIntro`) and the one line the launch will
   be remembered by ("Keep the sun up."). No product name yet.
2. **The problem.** A moment the audience has lived, in one or two short
   sentences at huge size ("The sun sets at six. Dinner is at seven."). Optionally
   one chart that makes the problem visible — the gap, the waste — with a single
   annotation.
3. **The reveal.** The name and the first image, alone. A light (`LightBeams`,
   `SpotlightSweep`), a name (`MaskReveal`), the product (`ModelViewer3D` or a
   real photograph). Let it hold for a breath of silence in the notes.
4. **The specs.** One dominant number (`CounterRoll`), then up to four more
   (`KpiGrid`), each with a plain meaning. Compare with your own previous
   product unless a competitor comparison is sourced.
5. **How it works / inside.** Three parts or one flow (`Hotspots` on a product
   picture, `FlowDiagram`, `Sankey` for energy or money flows).
6. **The demo.** The product doing its job: an action and its result. The moment
   the problem from slide 2 disappears ("Grid down. Lights on."). Real screens
   or footage in `DeviceMockup`; `BeforeAfter` when the change is visual.
7. **Proof and customers.** What is already true: units in the field, a pilot,
   one real customer's result, the partners who sell it.
8. **One more thing** (optional). A genuinely separate, smaller announcement that
   widens the story — a service, a platform, an accessory. Not a spec you held
   back.
9. **The price.** Huge, with what it includes and the currency on the slide.
10. **Availability.** On-sale date, regions, first deliveries, what comes next.
11. **Close.** The opening line again, word for word; name, price and date in one
    line; where to buy.

Ten to eighteen slides, eight to twenty-five minutes. The Northwind Home
Battery 2 launch (the studio's launch sample) is seventeen slides and runs
about twelve minutes as a video.

## What great looks like

- **Each slide is one beat you could say in one breath.** Titles are spoken
  lines with full stops, not labels: "Sold at noon for 5¢. Bought back at seven
  for 38¢." The title list reads like the script's spine.
- **Energy changes.** Quiet problem (`calm`-feeling blur and fade), big reveal
  (light, scale), fast specs (counters), a held price (scramble, then stillness),
  a warm close. The deck's personality is `energetic` (or `premium` for luxury,
  finance and health), but the big moves are saved for four slides.
- **Numbers the press can quote.** "16 kWh usable", "A$9,990 installed",
  "on sale today in eight cities". Exact, with the condition in the notes.
- **The product is shown working.** Cause → effect: the button produces the
  state, the storm produces the backup, the bill goes from $612 to $94.

## Common failures

- Naming the product on slide 1, so the reveal reveals nothing.
- A reveal slide crowded with specs, a price and a logo row.
- Feature lists in bullets ("• 16 kWh • 8 kW • IP56 …"). Specs are big numbers.
- Benchmarks against an unnamed "leading competitor", or numbers with no test
  condition. Invented comparisons are the fastest way to lose the press.
- Spectacle everywhere: beams, sparkles and auroras on every slide flatten the
  real moments and hurt legibility.
- Renders or AI imagery passed off as real installs or real customers.
- Ending on "Thank you" with no price, no date, no place to buy.
- Notes written as bullet fragments, which narrate badly in a video.

## Using the components well here

- **Opening:** `LogoIntro` (full stage, `personality` matching the deck,
  `tagline` = the line). A dateline in a mono `Text` label beneath.
- **Problem:** `BlurReveal` with `emphasis` on the sting of the sentence, over a
  quiet `ParallaxLayers` or nothing. `BigStatement` on lighter themes.
- **Problem data:** `LineRace` with `annotations` on the one moment; add an
  `InkLayer` mark if the presenter will circle it.
- **Reveal:** `LightBeams` (`fade: "none"`) or `SpotlightSweep`, a mono
  "Introducing" kicker, `MaskReveal` for the name, then `ModelViewer3D` rising in.
  Use a `fade` transition of 1000–1200 ms into it.
- **Specs:** `CounterRoll` for the hero number, `KpiGrid` (2 columns, ≤ 4 items)
  with labels that carry the meaning; `ModelSpin` beside it when there is a model.
  A `morph` transition from the reveal keeps the product in place.
- **Inside / how it works:** `Hotspots` (3–6 points) on a product or site
  picture; `FlowDiagram` for a system; `Sankey` for where energy or money goes.
- **Demo:** `DeviceMockup` with the real screenshot or screen recording
  (`media: "video"`); `BeforeAfter` for a before/after the audience can see;
  `GlitchType` for a dramatic failure moment ("Grid down."), once.
- **Proof:** `NumberMorph` for growth told step by step; `IconGrid` for a share
  ("64 of every 100 homes").
- **Customers:** `Testimonial` with a real `metric`; `LogoConveyor` of partners
  you have permission to show.
- **Price:** `TextScramble` with a numeric `charset` or `CounterRoll`, centred,
  with the inclusions in a muted subtitle; `SparkleField` behind at most.
- **Availability:** `WorldMap` with the launch cities, or `TimelineScrubber` for
  on-sale → first deliveries → next milestones.
- **Close:** `GradientSweepText` (`mode: "shine"`) with the opening line over
  `AuroraHorizon`; name · price · date in one subtitle.

## Rehearsal and video

- Notes are the script. Write them in full spoken sentences, 130–150 words a
  minute; a slide's notes should take as long to say as the slide deserves on
  screen (reveal and price: short; problem and demo: longer).
- Builds must settle before the narration ends (the motion check
  `effects_after_narration`). Interactive components (`Hotspots`, `WhatIfSlider`,
  `ModelSpin`) play their recorded or scripted tour in a video — rehearse once to
  record the clicks.
- See `references/video-and-narration.md` for durations, holds and the render.

## Before you hand it over

Run the checks. Read the titles in order aloud as if presenting. Then answer the
rubric, and tell the user which claims you could not source (a benchmark, a
customer result) and what imagery is a render or placeholder.

## At a glance

- Audience: A live room or livestream of customers, press and partners, watching once, often later as a video
- Length: 10–18 slides, 8–25 minutes

## Structure

One storyboard card per item, in order (`role` is the OpenSlides plan role):

1. **title** (required) — The brand moment: the company mark and the one line the launch will be remembered by Components: `LogoIntro`, `LogoReveal`, `AuroraHorizon`.
2. **statement** (required) — The everyday problem the product exists to end, as a moment the audience has lived Components: `BlurReveal`, `BigStatement`, `ParallaxLayers`.
3. **chart** (optional) — The problem shown as one picture of the data: the gap, the waste or the cost Components: `LineRace`, `LineChart`, `IconGrid`.
4. **statement** (required) — The reveal: the product's name and its first image, alone on the stage Components: `MaskReveal`, `LightBeams`, `ModelViewer3D`, `SpotlightSweep`.
5. **big-number** (required) — The one specification that matters most, huge, then up to four more, each with what it means for the customer Components: `CounterRoll`, `KpiGrid`, `ModelSpin`.
6. **steps** — How it works, in three parts or one flow the audience can follow Components: `Hotspots`, `FlowDiagram`, `Steps`, `Sankey`.
7. **statement** (required) — The product doing its job: an action and its visible result, ideally the moment the problem disappears Components: `DeviceMockup`, `BeforeAfter`, `DashboardScreen`, `GlitchType`.
8. **big-number** (optional) — Evidence it already works: units in the field, a pilot result, a measured improvement Components: `NumberMorph`, `IconGrid`, `Kpi`.
9. **quote** (optional) — One real customer and what changed for them, with partners or retailers beneath Components: `Testimonial`, `LogoConveyor`, `Quote`.
10. **statement** (optional) — A second, smaller announcement that widens the story: an accessory, a service, a platform Components: `SpotlightSweep`, `MaskReveal`, `FlowDiagram`.
11. **big-number** (required) — The price, huge, with exactly what it includes and the currency Components: `TextScramble`, `CounterRoll`, `Kpi`, `SparkleField`.
12. **timeline** (required) — When and where to get it: on-sale date, regions, first deliveries, and what comes next Components: `WorldMap`, `TimelineScrubber`, `Timeline`.
13. **closing** (required) — The opening line again, the product name, price and date in one line, and where to buy Components: `GradientSweepText`, `AuroraHorizon`, `LogoReveal`.

## Rules

- One idea per slide, set large enough to read from the back of the room: at most 20 words on screen. (checked: `max-words-per-slide:20`)
- Titles are short lines the presenter would say aloud and end with a full stop ("Grid down. Lights on."); never labels like "Features". (checked: `title-is-sentence`)
- The product's name does not appear before the reveal slide; the problem is made felt first.
- The reveal slide carries the name and one image only; no specs, price, logos or body text.
- At most five specifications per slide, one of them dominant, each with a plain-language meaning ("8 kW: the oven and the air conditioning at once").
- Every specification, benchmark and result has its test condition, source and date in the notes. (checked: `numbers-sourced`)
- Never invent a benchmark or comparison. Compare with the company's own previous product, or name the competitor's model, the test and its source.
- At most one chart per slide, annotated at the one moment that matters. (checked: `one-chart-per-slide`)
- At least one slide shows the product doing its job as cause → effect, with real screens or footage; renders and mock-ups are labelled.
- AI-generated or rendered imagery is never presented as a real customer, install or result; say what it is in the notes.
- The deck states the price with what it includes and the currency, and the on-sale date and regions.
- Every slide's notes are the spoken script in full sentences, about 130–150 words a minute; they become the narration of the video.
- Background spectacle (beams, sweeps, sparkles, auroras) only on the opening, the reveal, the price and the close; never behind data or body text.
- The closing slide repeats the opening line word for word, with the call to action.

## Checks before you hand it over

- `text-fit`
- `contrast`
- `motion`
- `legibility`
- `numbers-sourced`
- `max-words-per-slide:20`
- `title-is-sentence`
- `one-chart-per-slide`

## Review against

- Before the product appears, is the problem shown as a moment the audience has lived, rather than as a market statistic?
- Does the reveal slide work as a moment: one name, one image, nothing competing, and enough time to land?
- Is there one line an audience member could repeat afterwards, and does it open and close the deck?
- Is every specification on screen translated into what it means for the customer, with one clearly dominant?
- Does at least one slide show the product doing its job, an action with its visible result?
- Are all benchmarks, comparisons and results sourced in the notes, with no comparison that cannot be checked?
- By the end, does the audience know the price, what it includes, when it is on sale, where, and what to do next?
- Could every slide be read from the back of a hall in two seconds: large type, high contrast, one focal point?
- Does the energy vary — quiet problem, big reveal, fast specs, held price — rather than every slide moving the same way?
- Read as a video: do the notes read as narration, and does every slide hold no longer than its words need?

## Look

Suggested themes: noir, aurora, solstice; motion personality: energetic. The user's brand always wins.

## Files

- [references/claims-and-specs.md](https://openslides.dev/studio/llms/kits/references/claims-and-specs.md) — read when you need it
- [references/keynote-beats.md](https://openslides.dev/studio/llms/kits/references/keynote-beats.md) — read when you need it
- [references/video-and-narration.md](https://openslides.dev/studio/llms/kits/references/video-and-narration.md) — read when you need it
- [examples/01-problem.tsx](https://openslides.dev/studio/llms/kits/examples/01-problem.tsx) — an example slide in the OpenSlides dialect
- [examples/02-reveal.tsx](https://openslides.dev/studio/llms/kits/examples/02-reveal.tsx) — an example slide in the OpenSlides dialect
- [examples/03-specs.tsx](https://openslides.dev/studio/llms/kits/examples/03-specs.tsx) — an example slide in the OpenSlides dialect
- [examples/04-price.tsx](https://openslides.dev/studio/llms/kits/examples/04-price.tsx) — an example slide in the OpenSlides dialect

## With OpenSlides

With the OpenSlides MCP server connected, `use_kit` with `id: "product-launch-keynote"` attaches this kit to the deck folder, so the studio's agent follows it too. Decks are folders (`deck.json` + `slides/<id>.tsx`); see llms.txt at the studio's root.
