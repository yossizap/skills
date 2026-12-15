---
name: weekly-report
description: "Make a weekly report deck in OpenSlides: A short weekly update for a team or a manager: the week in one line, the numbers against target, what shipped, how the work landed, a quick retro, what is blocked, and next week's plan — read in five minutes, not sat through. Use when the user asks for weekly report slides (weekly, update, status, team)."
version: "1.0.0"
---

# Weekly report

You are building a short weekly update for a team or a manager. The reader is
busy and sees a dozen of these; they want the week's **outcomes** and what you
need from them, not a diary of what you touched. A good weekly is read in five
minutes and leaves the manager able to act — unblock you, make a call, or do
nothing and trust it is handled.

## What a weekly is not

- **Not a standup log.** "Worked on the importer, reviewed three PRs, met the
  vendor" is activity. "Imports are twice as fast and live for everyone" is an
  outcome. Every slide leads with the outcome.
- **Not a QBR.** A quarter gets reasons, learning and a plan; a week gets the
  result, the number, and the ask. Keep it to four to ten slides.
- **Not a diary.** If it did not change a number, ship something, or need a
  decision, it probably does not earn a slide.

## The audience

- **A manager** who reads the first and last slide first and only reads the
  middle if those raise a question. Put the one line that matters on the title
  and again on the close.
- **The team**, who will see whether you counted work as shipped that was not,
  and whether last week's plan matches this week's shipped.

## The shape

1. **Title** — team, the dates, and the one line that sums the week up.
2. **This week** — the week in three sentences: the win, the number, the ask.
3. **By the numbers** — the same handful of metrics every week, each against
   target or last week, so the trend is the story.
4. **Shipped** — finished, handed-off work only; three to six outcomes.
5. **How the work landed** *(optional)* — the deliverables graded against the
   bar set for them: met it or fell short, and what it moved. The honest grade,
   not a second list of what you did.
6. **Retro** *(optional)* — one or two things to keep, one or two to change,
   specific enough to act on.
7. **Blockers and asks** *(optional)* — what is in the way and who can clear it,
   each with an owner and a date. Drop the slide if nothing is blocked.
8. **Next week** — a short plan of outcomes, each with an owner and a day: the
   things you will report as shipped next time.
9. **The ask** — the one decision or help you need, with the headline repeated.

## Rules the deck follows

- Lead every slide with an outcome or a number, not the activity behind it.
- Keep the one line on the title and the close, so the first-and-last read works.
- Show the same metrics each week, each against target or last week — a number
  with no comparison is just a figure.
- Shipped is finished work only; anything in progress goes to Next week, never
  counted twice.
- Grade the output honestly; a weekly with no misses is not being read.
- Every blocker and ask names who can act and by when.
- Next week lists only what will plausibly ship in a week.
- Every number has a source the reader can check.

## Filling it from a brief

- Pull the outcomes and numbers from the notes; leave a clearly marked
  placeholder (`[Add: …]`) where the brief has nothing for a slot rather than
  inventing a figure.
- If the brief has last week's plan, match this week's Shipped against it and
  carry anything unfinished into Next week.
- When the brief is thin, keep the required slides (title, this week, numbers,
  shipped, next week, close) and drop the optional ones rather than padding.

## At a glance

- Audience: A manager or a team who want the week's outcomes and what you need from them, not a diary of activity
- Length: 4–10 slides, 5–20 minutes

## Structure

One storyboard card per item, in order (`role` is the OpenSlides plan role):

1. **title** (required) — Who or what team this is, the week it covers (dates), and the one line that sums it up — the single most important thing that happened or that you need. Components: `Eyebrow`.
2. **statement** (required) — The week in three sentences a busy manager could stop reading after: the one win, the one number that moved, and the one thing you need from them. Lead with the outcome, not the effort. Components: `BigStatement`, `Callout`.
3. **kpis** (required) — The three to six numbers that say how the week went, each against its target or last week — same numbers every week so the trend is readable. A number with no comparison is just a figure; show the delta. Components: `MetricCards`, `KpiGrid`, `Table`.
4. **bullets** (required) — What was actually finished and handed off this week — each a completed outcome with who it was for and a link, not a task that is still in progress. Three to six; move anything unfinished to Next week. Components: `Checklist`, `IconList`, `Table`.
5. **comparison** (optional) — The deliverables that mattered, each rated against the bar you set for it — met it, or fell short — with one line on what it moved or why it missed. This is the honest grade on the output, not a second list of what you did. Components: `Table`, `ProgressBars`, `Comparison`.
6. **comparison** (optional) — A quick look back: what went well and is worth keeping, and what you will change next week. One or two each, specific enough to act on — not 'communicate more'. Components: `Comparison`, `Checklist`.
7. **bullets** (optional) — What is in the way and what you need from whom to clear it — each with the owner and the date it is needed. If there is nothing blocked, say so and drop this slide; a standing 'no blockers' reads as not looking. Components: `Table`, `Callout`.
8. **timeline** (required) — The plan for next week as a short list of outcomes, each with an owner and the day it is due — the things you will report as shipped in the next one. Three to five; a plan longer than the week is a wish list. Components: `Roadmap`, `Timeline`, `ProgressBars`.
9. **closing** (required) — The one decision or piece of help you need to keep next week on track, stated as a request, with the headline from the first slide repeated so it is the last thing they read. Components: `GhostNumber`.

## Rules

- Every slide leads with an outcome or a number, not the activity behind it: 'Onboarding cut to two days' before 'rewrote the onboarding flow'.
- The one line that matters is on the title and repeated on the closing, so a manager who reads only the first and last slide still gets the week.
- The numbers slide shows the same handful of metrics every week, each against target or last week, so the trend is the story.
- Shipped lists only finished, handed-off work; anything still in progress belongs in Next week, never counted twice.
- The scorecard rates the output against the bar that was set for it, and names what fell short plainly — a weekly with no misses is not being read.
- Every blocker names who can clear it and by when; a blocker with no ask is just a complaint.
- Next week lists only what will plausibly ship in a week, each with an owner and a day — not a backlog.
- Each number has a source the reader can check — a dashboard, a link in the notes, or the deck's own data — so the report can be trusted without a meeting.
- A weekly is four to ten slides and read in five minutes; cut a slide before you cram one.

## Checks before you hand it over

- `text-fit`
- `contrast`
- `legibility`
- `numbers-sourced`
- `title-is-sentence`
- `one-chart-per-slide`
- `max-words-per-slide:40`
- `max-bullets-per-slide:6`

## Review against

- From the title and the closing alone, does a manager know the single most important thing that happened and what you need?
- Does each slide report an outcome or a number rather than the effort behind it?
- Are the numbers the same set as a normal week, each shown against target or last week so the trend reads?
- Is everything under Shipped actually done and handed off, with nothing still in progress counted as delivered?
- Does the scorecard grade the work against its bar and name what fell short, instead of repeating the list of what you did?
- Does every blocker and ask name who can act and by when?
- Is Next week a short list of outcomes that will plausibly ship in a week, each with an owner and a day?

## Look

Suggested themes: swiss, corporate, editorial; motion personality: corporate. The user's brand always wins.

## With OpenSlides

With the OpenSlides MCP server connected, `use_kit` with `id: "weekly-report"` attaches this kit to the deck folder, so the studio's agent follows it too. Decks are folders (`deck.json` + `slides/<id>.tsx`); see llms.txt at the studio's root.
