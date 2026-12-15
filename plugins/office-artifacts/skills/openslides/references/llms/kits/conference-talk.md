---
name: conference-talk
description: "Make a conference talk deck in OpenSlides: A 15–40 minute talk built from assertion-evidence slides: one takeaway stated early and at the end, a story with a turn, a demo with a fallback, and a last slide that stays up for Q&A. Use when the user asks for conference talk slides (talk, conference, keynote, meetup)."
version: "1.0.0"
---

# Conference talk

You are building the slides for a talk a person will **give** — standing up,
in a room, then again on a recording. The slides are not the talk. The talk is
what the speaker says; the slides are the evidence the room looks at while
they say it. A slide the speaker could read aloud is a slide that competes
with the speaker.

## The audience

- **Peers in a room**, many of them on a laptop or phone, half-listening until
  something makes them look up. The back row is 20–30 metres from a projector
  that is dimmer than your screen.
- **The recording**, watched later at 1.5× by people who missed it. They see the
  slides full-frame and hear the speaker; anything that only works with a
  laser pointer is lost.
- They came for **one idea they can use**. If they can repeat it at lunch, the
  talk worked.

## The method: assertion-evidence

Each content slide has two parts and only two:

1. **An assertion headline**: one sentence, at most two lines, that states the
   slide's point as a claim ("Retries doubled our p99 latency"), not a topic
   ("Retries").
2. **Visual evidence** for that claim: a chart with the point annotated, a
   diagram, a short code sample, a photo, one number. Not bullets.

This is Michael Alley's assertion-evidence approach (Penn State), backed by
his and colleagues' studies showing audiences understand and remember more
from sentence headlines plus visuals than from topic-plus-bullets slides. See
`references/assertion-evidence.md` for patterns and rewrites.

## The arc

Hook → takeaway → tension → turn → how it works → proof → limits → what to do → takeaway again.

1. **Title.** The talk's promise, the speaker, the event, a short URL for the
   slides. People photograph the first slide; give them the URL there.
2. **Hook.** Start inside the problem: the outage, the surprising number, a
   question to the room. Not an agenda, not "about me". Thirty seconds about the
   speaker can come after the hook, said rather than shown.
3. **The one idea.** The takeaway, in one sentence, on its own slide, within the
   first three slides. The audience now knows where the talk is going.
4. **Tension.** Evidence that the problem is real and bigger than people
   assume: one chart, one claim. Then what people usually try and why it fails.
5. **The turn.** The insight that changes the picture. Give it a slide of its
   own and a beat of silence.
6. **How it works.** The mechanism, as steps or a flow the room can follow.
7. **Proof.** A demo, code, a before/after, then the result as one measured
   number. Every live demo has a recorded fallback.
8. **Limits.** Where the idea breaks. Saying it first earns trust and shortens
   the hostile questions.
9. **Monday.** Two or three things the audience can do next week.
10. **Close.** The takeaway again, word for word, with the slides URL and
    contact. This slide stays up for the whole Q&A.

For talks over 20 minutes, add a three-part roadmap after the takeaway and a
section opener (`SectionDivider` or `Agenda` with `current`) at each part.

## What great looks like

- **The headlines alone are the talk.** Read them in order and you could give a
  short version of it. `title-is-sentence` must pass on every content slide.
- **Twenty-five words or fewer** on screen per slide. If the speaker needs
  prompts, they go in the notes, not on the slide.
- **Notes are the script.** Write 60–150 words per slide in the speaker's voice:
  what they say, where they pause, when they click. The video's narration and
  subtitles come from these notes, so write them to be spoken.
- **Readable from the back row.** Nothing under 28 px on the 1920 stage; chart
  labels and code included. A dense chart is zoomed to the part that matters
  and the rest is cut.
- **Builds follow speech.** Click-triggered reveals where the speaker controls
  the moment (the turn, the result); auto builds elsewhere. One emphasis per
  slide.
- **High contrast, dark or light, chosen for the room.** Dark themes (`noir`)
  suit dim halls and recordings; light themes wash out less on weak
  projectors in daylight rooms. Ask if the venue is known.

## Common failures (look for these in your own draft)

- Topic titles ("Background", "Architecture", "Results") with bullet lists.
- An agenda or a biography as slide 2.
- The takeaway never stated, or stated only at the end.
- Screenshots of code or dashboards that nobody past row five can read.
- A live demo with no fallback.
- A chart with eight series and no annotation.
- "Thank you! Questions?" as the last slide, leaving nothing useful on screen
  for ten minutes of Q&A.
- Slides that only work with a pointer ("as you can see here…"), which fail on
  the recording.
- An interaction (poll, quiz) dropped in to wake the room, unconnected to the
  argument.

## Using the components well here

- **Hook and turn:** `BigStatement` with the key phrase in `emphasis`;
  `ScribbleHighlight` for the one phrase to remember (once per talk);
  `BlurReveal` for the turn on a dark theme. A `QuizReveal` hook works when the
  room's wrong guess *is* the surprise.
- **Takeaway and close:** `BigStatement` or `PosterType`, the same words both
  times. Nothing ambient on the close: it is on screen for ten minutes.
- **Evidence charts:** `LineChart` / `BarChart` with `highlight` on the point;
  `LineRace` with `annotations` when the story unfolds over time (the speaker
  talks while it draws). Add a `Callout` or `InkLayer` mark on the one point
  that matters.
- **Mechanism:** `FlowDiagram` (up to ~8 nodes, `highlight` the new part);
  `Steps` for 3–4 steps; `PathDraw` for a sketch that draws itself.
- **Code and demos:** `TypewriterCode` for 3–8 lines typed as the speaker
  talks; `Terminal` for a CLI run; `CodeBlock` with `highlightLines` for a diff
  or the one line that matters; `CodeRunner` to compute a number live. Always
  `fontSize` ≥ 28. Put the recorded demo in a `DeviceMockup` with the video as
  `src` on the next slide.
- **Result:** `Kpi` with `caption` stating the conditions; `NumberMorph` for a
  before → after walk.
- **Interaction (sparingly):** `Tally` for a show of hands that feeds the
  argument; `QuizReveal` for a prediction. Both need the presenter; in a video
  their scripted auto-play runs.
- **Section openers:** `SectionDivider` with a claim, not a topic.

## Length and time

| Slot | Slides | Notes |
|---|---|---|
| Lightning (5 min) | 6–10 | Hook, takeaway, one proof, Monday, close. No roadmap. |
| Standard (20–30 min) | 15–25 | Full arc; one demo; one interaction at most. |
| Keynote / long (40+ min) | 25–40 | Three parts with openers; two proofs; a second interaction. |

About one slide per 60–120 seconds. Fast statement slides are fine; five text
slides in a row are not.

## The recording

The talk will be exported (`openslides-render`) with the notes as narration or
the speaker's rehearsal take. So: no slide depends on a pointer; every build
has a sensible auto-play order; click steps match the script's sentences; a
slide's `duration` is set only when there is no narration. Interactive
components play their scripted auto-play in the video — check it shows the
point.

## Before you hand it over

Run the checks. Read the headlines aloud in order. Check the takeaway sentence
appears early and on the last slide, identically. Answer the rubric yourself
and tell the speaker which items depend on them (a real result to quote, the
demo recording, the venue's projector).

## At a glance

- Audience: A room of peers at a conference or meetup, seen from the back row, and later on a recording
- Length: 12–30 slides, 15–40 minutes

## Structure

One storyboard card per item, in order (`role` is the OpenSlides plan role):

1. **title** (required) — The talk's title as a promise, the speaker's name, the event and a URL for the slides Components: `Eyebrow`, `MaskReveal`.
2. **statement** (required) — A surprising fact, a failure or a question that makes the room want the answer Components: `BigStatement`, `ScribbleHighlight`, `QuizReveal`.
3. **statement** (required) — The single takeaway, said out loud in one sentence before any detail Components: `BigStatement`, `PosterType`.
4. **agenda** (optional) — Three parts, named as claims, so the room knows how long the climb is Components: `Agenda`.
5. **chart** (required) — Evidence that the problem is real and bigger than people think: one chart, one claim Components: `LineChart`, `BarChart`, `LineRace`, `Kpi`.
6. **comparison** — What people usually try and why it fails, against what actually works Components: `Comparison`, `BeforeAfter`.
7. **statement** (required) — The insight that changes the picture: the moment the talk pivots from problem to answer Components: `BigStatement`, `BlurReveal`, `ScribbleHighlight`.
8. **steps** (required) — The idea as a mechanism: three or four steps, or a flow the room can follow Components: `FlowDiagram`, `Steps`, `PathDraw`.
9. **steps** — The idea working: a demo, a code sample or a before/after, with a recorded fallback Components: `TypewriterCode`, `Terminal`, `CodeRunner`, `DeviceMockup`.
10. **big-number** (required) — What changed when the idea was applied, as one measured number with its context Components: `Kpi`, `NumberMorph`, `CounterRoll`.
11. **quote** (optional) — Someone who applied it, in their words, or the room's own answer to a question Components: `Quote`, `Tally`, `QuizReveal`.
12. **bullets** — When not to use the idea: the honest limits, before someone asks Components: `IconList`, `Callout`.
13. **steps** (required) — What the audience can do on Monday: two or three concrete first steps Components: `Steps`, `Checklist`.
14. **closing** (required) — The takeaway again, word for word, with the slides URL and contact — the slide that stays up during Q&A Components: `BigStatement`, `Eyebrow`.

## Rules

- Every content slide's headline is a full-sentence assertion of its point ("Retries doubled our tail latency"), never a topic label ("Retries"). (checked: `title-is-sentence`)
- The body of a slide is visual evidence for its headline — a chart, a diagram, code, a picture or one number — not a bulleted list. At most one list slide in the whole talk.
- No more than 25 words on screen per slide; the speaker says the rest. Detail goes in the notes. (checked: `max-words-per-slide:25`)
- One chart per slide, with the point annotated; delete gridlines and series that do not serve the headline. (checked: `one-chart-per-slide`)
- Nothing on screen smaller than 28 px on the 1920 stage (about 18 pt); chart labels and code at 28 px or more. If it cannot be read from the back row, cut it or zoom it. (checked: `legibility`)
- The single takeaway is stated in one sentence within the first three slides and again, word for word, on the last.
- Every slide has speaker notes written as what the speaker says, in their voice, 60–150 words per slide; the recording's narration and subtitles come from them.
- Every number on screen has its source, date and conditions in the notes. (checked: `numbers-sourced`)
- Code on a slide is at most 8 lines, at 28 px or more, with the line that matters highlighted; long code lives in a repo linked on the last slide.
- Every live demo has a recorded fallback (a DeviceMockup with the video, or a static before/after) on the next slide or one click away.
- At most two audience-interaction moments (QuizReveal, Tally) per talk, each tied to the argument, not used as a warm-up gimmick.
- The last slide is the takeaway plus slides URL and contact; it carries no 'Thank you' or bare 'Questions?' and has no looping motion that distracts during Q&A.
- Builds reveal the argument in speaking order (click-triggered where the speaker paces it); no ambient loops behind charts or code. (checked: `motion`)
- Plan about one slide per 60–120 seconds of talk; a section opener or a statement may be quicker, a demo slower.

## Checks before you hand it over

- `text-fit`
- `contrast`
- `motion`
- `legibility`
- `numbers-sourced`
- `max-words-per-slide:25`
- `title-is-sentence`
- `one-chart-per-slide`

## Review against

- Can you state the talk's one takeaway after slide 3, and is it the same sentence on the last slide?
- Read only the headlines in order: do they form the argument as full-sentence claims, with a clear turn from problem to answer?
- Does each slide's body prove its headline with a visual (chart, diagram, code, picture, number) rather than restate it in bullets?
- Does the opening give the room a reason to listen within the first minute, rather than an agenda or a biography?
- Would every word, label and line of code be readable from the back of a 300-seat room on a projector?
- If the network or the demo fails, is there a fallback slide that still proves the point?
- Does the room leave with two or three concrete things to try, and the limits of the idea?
- Would the deck make sense on a recording with the speaker's notes as narration — no 'as you can see here' pointing at nothing?
- Is the slide count right for the slot (about one slide per 1–2 minutes), with no stretch of five or more text-only slides?

## Look

Suggested themes: noir, editorial, swiss; motion personality: energetic. The user's brand always wins.

## Files

- [references/assertion-evidence.md](https://openslides.dev/studio/llms/kits/references/assertion-evidence.md) — read when you need it
- [references/delivery-and-room.md](https://openslides.dev/studio/llms/kits/references/delivery-and-room.md) — read when you need it
- [examples/01-takeaway.tsx](https://openslides.dev/studio/llms/kits/examples/01-takeaway.tsx) — an example slide in the OpenSlides dialect
- [examples/02-evidence.tsx](https://openslides.dev/studio/llms/kits/examples/02-evidence.tsx) — an example slide in the OpenSlides dialect
- [examples/03-code.tsx](https://openslides.dev/studio/llms/kits/examples/03-code.tsx) — an example slide in the OpenSlides dialect
- [examples/04-close.tsx](https://openslides.dev/studio/llms/kits/examples/04-close.tsx) — an example slide in the OpenSlides dialect

## With OpenSlides

With the OpenSlides MCP server connected, `use_kit` with `id: "conference-talk"` attaches this kit to the deck folder, so the studio's agent follows it too. Decks are folders (`deck.json` + `slides/<id>.tsx`); see llms.txt at the studio's root.
