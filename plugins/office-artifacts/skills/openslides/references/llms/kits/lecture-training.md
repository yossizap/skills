---
name: lecture-training
description: "Make a lecture or training session deck in OpenSlides: A lesson built to be learned, not just heard: measurable objectives, Gagné's nine events as the arc, worked examples before practice, a check for understanding every 10–15 minutes, and a recap that makes learners retrieve. Use when the user asks for lecture or training session slides (education, training, lecture, workshop)."
version: "1.0.0"
---

# Lecture or training session

You are building a lesson. Success is not that the session was interesting; it
is that, afterwards, learners **can do something they could not do before**,
and still can next week. Design backwards from that: decide what learners will
be able to do, decide how you will see them do it, then build the teaching
that gets them there.

## The audience

- **Learners**, whose working memory is the bottleneck. New material competes
  for a few slots of attention; every decoration, every duplicated caption and
  every second concept on a slide takes one.
- **An instructor** who will talk over the slides, run exercises and read the
  room. The notes are their teaching script: what to say, what to ask, how long
  to wait, what the common wrong answers are.
- Often **a learner reading later** (posted slides, an LMS) or watching a
  recording. The notes and the worked examples must make sense without the
  instructor.

## The arc: the nine events of instruction

Robert Gagné's nine events give the session its order. The kit's structure
follows them; a long session repeats events 4–7 once per chunk.

1. **Gain attention** — a problem, puzzle or case learners cannot yet solve.
2. **State the objectives** — two to four, each a measurable verb plus what is
   done ("Calculate the break-even point for a single product").
3. **Recall prior knowledge** — connect to what they know; surface the common
   misconception now so you can fix it.
4. **Present the content** — one concept per slide, in chunks of 10–15 minutes.
5. **Provide guidance** — a fully worked example, every step shown and reasoned.
6. **Elicit performance** — learners try one now, with a timer.
7. **Give feedback** — the model answer beside the common mistakes, and why.
8. **Assess** — one check question per objective.
9. **Enhance retention and transfer** — a retrieval recap and a task that uses
   the skill somewhere new.

See `references/learning-objectives.md` for writing objectives and
`references/checks-for-understanding.md` for check patterns and how to write
answer options that diagnose.

## What great looks like

- **Objectives you can observe.** "Explain", "calculate", "choose between",
  "debug", "draft" — not "understand", "know about", "appreciate". Two to four
  per session. Every objective is taught, practised and assessed; every slide
  serves an objective.
- **A check every 10–15 minutes.** Roughly every 4–6 content slides there is a
  `QuizReveal`, `FlipCards`, `Tally` or a practice slide. Wrong options are
  real misconceptions, and the notes say what each wrong answer reveals.
- **Worked example, then practice, then feedback.** The exercise asks for the
  same kind of thinking as the example. A faded example (first steps done,
  last ones left to the learner) is the best bridge.
- **One concept per slide, narrated, not captioned.** Mayer's multimedia
  principles: cut what does not serve learning (coherence), point at what
  matters (signalling), split complex ideas into learner-paced pieces
  (segmenting), and do not put the narration on screen as well (redundancy).
- **Headlines that teach.** Each headline states what the slide teaches as a
  sentence ("Fixed costs do not change with volume"), so a learner reviewing
  the slides later reads the lesson in the headlines.
- **Calm motion.** `calm` personality. Builds that pace a worked example step
  by step on click; no ambient backgrounds on teaching slides.

## Common failures (look for these in your own draft)

- No objectives, or objectives that say "understand X".
- Forty minutes of content, then "Any questions?" as the only check.
- An exercise with no worked example before it, or one that tests something
  the session did not teach.
- Slides of full sentences that the instructor reads aloud.
- Two or three new terms introduced on one slide.
- A summary slide of bullets as the recap, which learners re-read and forget.
- Quiz questions with one plausible answer and three jokes.
- Decorative stock photos, gradients and motion on teaching slides.
- Small code or formulas that only the front row can read.

## Using the components well here

- **Attention:** `QuizReveal` with a question learners will get wrong;
  `BeforeAfter` for a visible change the session explains; `BigStatement` for a
  surprising claim.
- **Objectives:** `IconList` with a check or target icon per objective, or a
  `Checklist` the instructor ticks off at the end of the session (the same
  items, re-shown at the recap).
- **Recall:** `FlipCards` for "what do you already know about…"; `Comparison`
  with "You know" / "Today adds".
- **Concepts:** `FlowDiagram` or `Steps` for processes; `PathDraw` for a
  diagram that draws as it is explained; `BarChart` / `LineChart` with
  `highlight` for data; `Callout` on the one thing to notice.
- **Worked examples:** `Stepper` (presenter-paced steps with a kicker and
  body); `CodeBlock` with `highlightLines` for the line being discussed;
  `CodeRunner` to run the example live; `Table` for a calculation laid out.
- **Checks:** `QuizReveal` (one question, 3–4 options, `explanation` that names
  the misconception); `FlipCards` for several quick recall prompts; `Tally` for
  a show of hands; `RevealList` for "name the five…" before revealing.
- **Practice:** `Stopwatch` (`mode: "timer"`) with the task in its `label`;
  `SpinWheel` to pick who answers (only where picking is low-stakes);
  `Checklist` for the steps to complete.
- **Recap:** `FlipCards` or `CardDeck` so learners answer before the card turns;
  `RevealList` of the key points, each guessed before it is shown.
- **Sections:** `Agenda` with `current` at each chunk; `SectionDivider` for long
  sessions.

## Length and time

| Format | Slides | Checks | Notes |
|---|---|---|---|
| 30-minute training | 12–16 | 2 + practice | One chunk, one worked example, one exercise |
| 50–60 minute lecture | 18–25 | 3–4 + practice | Two or three chunks; a break or activity at ~25 min |
| 90-minute workshop | 25–35 | 5–6 + 2 exercises | Three chunks, a break slide, longer practice |

Plan about 2–3 minutes per teaching slide and 5–15 minutes per exercise.

## Video and online delivery

A recorded lesson (`openslides-render`) uses the notes as narration or the
instructor's rehearsal take; interactive checks play their scripted auto-play,
so in a video write the notes to say "pause the video and choose" before the
reveal. Burned-in or sidecar captions come from the take. Online, a `Tally`
counts nothing remote; ask learners to answer in chat instead and say so in the
notes.

## Before you hand it over

Run the checks. List the objectives and, for each, the slides that teach,
practise and assess it; fix any gap. Count content slides between checks.
Answer the rubric yourself and tell the instructor what only they can supply
(the real dataset, the class's common mistakes, timings from a past run).

## At a glance

- Audience: Learners in a classroom, a workshop or an online session who must be able to do something afterwards
- Length: 12–30 slides, 30–90 minutes

## Structure

One storyboard card per item, in order (`role` is the OpenSlides plan role):

1. **title** (required) — The session's title as the capability learners will gain, with the course, the session number and the instructor Components: `Eyebrow`, `PosterType`.
2. **statement** (required) — Gain attention: a problem, a puzzle or a real case the session will let learners solve Components: `BigStatement`, `QuizReveal`, `BeforeAfter`.
3. **bullets** (required) — Two to four learning objectives, each starting with a measurable verb (calculate, explain, choose, debug), never 'understand' or 'know' Components: `IconList`, `Checklist`.
4. **comparison** — Stimulate recall: connect to what learners know, or surface a common misconception to fix Components: `FlipCards`, `Comparison`, `QuizReveal`.
5. **agenda** (optional) — The session's chunks, each mapped to an objective, with where the practice and breaks fall Components: `Agenda`, `Timeline`.
6. **steps** (required) — Present the content in one small chunk: one concept, explained with a diagram or steps, not a wall of text Components: `FlowDiagram`, `Steps`, `Stepper`, `PathDraw`.
7. **steps** (required) — Provide guidance: a fully worked example, step by step, with the reasoning at each step Components: `Stepper`, `CodeBlock`, `CodeRunner`, `Table`.
8. **bullets** (required) — A check for understanding on the concept just taught: a question whose wrong answers reveal the misconception Components: `QuizReveal`, `FlipCards`, `Tally`.
9. **chart** — The next chunk: one concept with its evidence or visual, building on the first Components: `BarChart`, `LineChart`, `FlowDiagram`, `Comparison`.
10. **steps** (required) — Elicit performance: an exercise learners do now, with the task, the time and what to hand back Components: `Stopwatch`, `Checklist`, `SpinWheel`.
11. **comparison** (required) — Give feedback: the model answer beside the common mistakes, and why each mistake happens Components: `Comparison`, `BeforeAfter`, `RevealList`.
12. **bullets** (required) — Assess against the objectives: one question per objective, answered without notes Components: `QuizReveal`, `FlipCards`, `Tally`.
13. **bullets** (required) — Enhance retention: learners retrieve the key points (cards they flip, a list they complete) rather than read a summary Components: `FlipCards`, `RevealList`, `CardDeck`.
14. **closing** (required) — Transfer: where learners will use this next, the one task to do before the next session, and where the materials are Components: `Checklist`, `Timeline`, `Eyebrow`.

## Rules

- The deck has an objectives slide within the first three slides, with two to four objectives, each starting with a measurable verb (Bloom's revised taxonomy); 'understand', 'know', 'learn about' and 'be aware of' are not allowed.
- Every objective is taught by at least one content slide, practised in one exercise and assessed by at least one check question; name the objective in each of those slides' notes.
- A check for understanding (QuizReveal, FlipCards, Tally or a practice slide) at least every 4–6 content slides, or about every 10–15 minutes.
- Every practice exercise is preceded by a fully worked example of the same kind of problem.
- One concept per slide; a slide that introduces two new terms is two slides.
- No more than 35 words on screen per slide; the explanation is spoken and in the notes, not duplicated on screen. (checked: `max-words-per-slide:35`)
- Use signalling: the headline states what the slide teaches as a sentence, and the one thing to look at is highlighted (highlight, Callout, ScribbleHighlight). (checked: `title-is-sentence`)
- At most one chart or diagram per slide, so attention is not split. (checked: `one-chart-per-slide`)
- Coherence: no decorative backgrounds, stock images or ambient motion on teaching slides; save atmosphere for the title and section openers.
- Practice slides carry the task, the time limit and the expected output in three short lines, with a Stopwatch for timed work.
- Every fact, figure and dataset used in an example has its source in the notes; invented teaching data is labelled as such. (checked: `numbers-sourced`)
- Readable from the back of the room and on a shared screen: body and labels at 28 px or more on the 1920 stage; code at 28 px or more and at most 12 lines. (checked: `legibility`)
- Every image has alt text; colour is never the only carrier of meaning; slides read correctly with captions for a recorded or online session. (checked: `contrast`)
- Chunks of at most 10–15 minutes of new content, each ending in a check or practice; a session over 50 minutes includes a break slide.

## Checks before you hand it over

- `text-fit`
- `contrast`
- `motion`
- `legibility`
- `numbers-sourced`
- `max-words-per-slide:35`
- `title-is-sentence`
- `one-chart-per-slide`

## Review against

- Is there an objectives slide early, with two to four objectives that each start with a measurable verb and describe something a learner could be observed doing?
- Is every objective taught, practised and assessed somewhere in the deck, and is there no content that serves no objective?
- Is there a check for understanding at least every 4–6 content slides, with answer options that reveal specific misconceptions?
- Does a fully worked example come before each exercise, and does the exercise ask for the same kind of thinking?
- Does each teaching slide carry one concept, with no decoration and no on-screen text that merely duplicates the narration?
- On each teaching slide, is it obvious where to look first, from the headline and one highlight?
- Can a learner start each exercise from the slide alone: task, time and expected output stated?
- Does the recap make learners recall (flip, guess, complete) rather than re-read a summary, and does it end with a transfer task?
- Would the deck work for a learner reading it later, or with low vision, or watching a recording with captions?

## Look

Suggested themes: corporate, editorial, swiss; motion personality: calm. The user's brand always wins.

## Files

- [references/checks-for-understanding.md](https://openslides.dev/studio/llms/kits/references/checks-for-understanding.md) — read when you need it
- [references/learning-objectives.md](https://openslides.dev/studio/llms/kits/references/learning-objectives.md) — read when you need it
- [examples/01-objectives.tsx](https://openslides.dev/studio/llms/kits/examples/01-objectives.tsx) — an example slide in the OpenSlides dialect
- [examples/02-worked-example.tsx](https://openslides.dev/studio/llms/kits/examples/02-worked-example.tsx) — an example slide in the OpenSlides dialect
- [examples/03-check.tsx](https://openslides.dev/studio/llms/kits/examples/03-check.tsx) — an example slide in the OpenSlides dialect
- [examples/04-practice.tsx](https://openslides.dev/studio/llms/kits/examples/04-practice.tsx) — an example slide in the OpenSlides dialect

## With OpenSlides

With the OpenSlides MCP server connected, `use_kit` with `id: "lecture-training"` attaches this kit to the deck folder, so the studio's agent follows it too. Decks are folders (`deck.json` + `slides/<id>.tsx`); see llms.txt at the studio's root.
