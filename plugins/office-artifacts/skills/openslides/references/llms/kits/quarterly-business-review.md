---
name: quarterly-business-review
description: "Make a quarterly business review deck in OpenSlides: A QBR that leads with the answer: results against plan and last year, why they moved, what worked and what did not, the outlook, and the decisions needed. Use when the user asks for quarterly business review slides (qbr, business-review, quarterly, results)."
version: "1.0.0"
---

# Quarterly business review

You are building the deck a team uses to account for a quarter: what it
committed to, what happened, why, and what it needs next. The room already
knows the business. They do not need a tour; they need **the answer, the
reasons, and the decisions**, in that order.

## The audience

- **Executives or a leadership team** reviewing several teams in a day, or a
  key customer's sponsors in a customer QBR. They read the numbers before the
  words and look straight for the misses.
- **They know last quarter's plan.** If a promise is missing from this deck,
  they notice. Report on it.
- Many will read the deck as a pre-read and come with questions. The slides
  carry the evidence; the notes carry what you would say.

## The arc: answer first

Write it as a pyramid (Barbara Minto, *The Pyramid Principle*): the governing
thought on top, then the three or four reasons, then the evidence. In speaking
order that is **SCQA** compressed into the first two slides:

- *Situation*: what we set out to do this quarter (the plan).
- *Complication*: what happened against it.
- *Question*: so where does that leave us?
- *Answer*: the one-line verdict and the idea to take away.

Then the body proves it:

1. **Title** — the quarter and the verdict in the subtitle.
2. **The answer** — one sentence: how the quarter went against plan and the one
   idea to take away ("Storage now earns almost half of our gross profit").
3. **Agenda** — only past ten slides; the last item is the decisions.
4. **Headline result** — one number, with plan and last year beside it.
5. **Against plan** — every committed metric: plan, actual, variance, status.
6. **What drove it** — by segment, region or product, or a price/volume/mix
   bridge. One chart, the driver highlighted.
7. **Trend** (optional) — the last four to eight quarters against the target.
8. **What worked / what held us back** — causes, not adjectives.
9. **Customer or field voice** (optional) — one real voice that explains a number.
10. **Leading indicators** — pipeline, backlog, bookings, coverage: what next
    quarter already looks like.
11. **Next quarter** — three to five priorities with owners and dates,
    including last quarter's slipped items with new dates.
12. **Outlook** — guidance or forecast, the change from last time, and what has
    to be true.
13. **Decisions** — two or three asks the room can say yes or no to.

Eight to fourteen slides; 20–45 minutes including discussion. Detail that a
few people need goes in an appendix after the decisions slide.

## What great looks like

The Northwind Q2 sample deck (`fixtures/studio/northwind`) is the reference:

- The titles are findings: "Q2 was our first quarter above $180 million in
  revenue" → "Every region grew. Southeast Asia grew 61%." → "Storage sold
  itself, while permits in Japan cost us 11 MW" → "Our backlog already covers
  more than half of what the second half needs" → "Two decisions today."
- One idea is named early and the rest of the deck supports it.
- Numbers are exact, with their units and periods ("$184.6M, +32% on Q2
  2025"); sources and "unaudited" are in captions or notes.
- Misses are on the slide (the 11 MW delayed by permits) with a cause and a
  date.
- It closes on decisions with amounts and the reasoning in the notes.

## Common failures

- A "highlights" slide of ten bullets instead of one answer.
- Topic titles ("Financials", "Sales update", "Regional performance").
- Numbers with no comparison: "$184.6M revenue" without plan or last year.
- Only the beats; misses moved to an appendix or a footnote.
- Variance explained with adjectives ("a challenging market") rather than a
  cause and a size.
- Bookings, billings and revenue used interchangeably; a metric that changes
  unit between slides.
- A chart per metric: ten charts, none of them argued.
- Next-quarter priorities with no owner or date; last quarter's promises
  silently dropped.
- Ending on "Thank you" with no decision asked for.

## Using the components well here

- **The answer:** `BigStatement` with `emphasis` on the phrase that matters;
  beside it a `Donut` only when the idea is a share ("almost half").
- **Headline:** `Kpi` (`count-up`, `delta` vs last year) with a `KpiGrid` of 2–4
  supporting numbers whose labels say what they are measured against. Use
  `NumberMorph` to walk the headline through the last five quarters when the
  climb is the story.
- **Against plan:** a `Table` with columns Metric / Plan / Actual / Variance /
  Status, `highlightRow` on the biggest miss. `ProgressBars` when the review is
  of goals partway done.
- **Drivers:** `BarChart` with two `series` (this year, last year) and
  `highlight` on the segment the title names, plus one `Callout` explaining it.
  `Sankey` for where revenue came from and went (region → product → profit).
  `StreamGraph` when the change in mix is the point. A plan-to-actual bridge
  is a `Table` of signed steps (Plan, Volume, Price, Mix, Timing, Actual) —
  `BarChart` has no negative or floating bars, so never fake a waterfall with it.
- **Trend:** `LineChart` with a `target` line for the plan run rate.
- **What worked / held back:** `Comparison`, two columns, tones `good` and
  `bad`, three items a side, each a cause.
- **Leading indicators:** `KpiGrid` of pipeline, coverage and backlog; `Funnel`
  for a stage-by-stage pipeline.
- **Next quarter:** `Roadmap` (quarters as columns, `status` now/next/risk) or a
  `Timeline` of dated milestones; `Checklist` for last quarter's promises.
- **Outlook:** a horizontal `BarChart` of actual vs needed vs covered, and a
  `Kpi` for the guidance with its change as `delta`. `WhatIfSlider` only when the
  room will discuss sensitivity live.
- **Decisions:** `GhostNumber` numerals with each ask as a title-size line and
  the reason beneath; reveal each on click.

Motion is `corporate`: count-up on the headline, grow on bars, lines on titles.
No ambient backgrounds behind numbers.

## Length and time

| Format | Slides | Time |
|---|---|---|
| Team QBR to leadership | 8–12 + appendix | 20–30 min, half of it discussion |
| Company QBR / all-hands version | 10–14 | 30–45 min |
| Customer QBR (account review) | 8–10 | 30 min: value delivered, usage, issues, next quarter's plan, asks |

For a customer QBR, the "headline" is the value the customer got (usage,
outcomes against their goals), the misses are open issues with dates, and the
decisions are joint next steps.

## Before you hand it over

Read the titles in order: result → why → what we learned → what next →
decisions. Check every number has a comparison and a source. Load
`references/metrics-and-definitions.md` when the user's numbers need labels,
and `references/variance-narrative.md` when you write the drivers and the
worked/held-back slides. Tell the user which comparisons or causes their
material did not give you.

## At a glance

- Audience: Leadership team, executives or a key customer's sponsors in a 30–60 minute review, most of whom already know the business
- Length: 8–14 slides, 20–45 minutes

## Structure

One storyboard card per item, in order (`role` is the OpenSlides plan role):

1. **title** (required) — Company or team, the quarter, and the one-line verdict on it Components: `Eyebrow`, `PosterType`.
2. **statement** (required) — The answer first: how the quarter went against plan and the single idea the audience should leave with Components: `BigStatement`, `Donut`, `Callout`.
3. **agenda** (optional) — What the review covers, ending with the decisions Components: `Agenda`.
4. **big-number** (required) — The headline result as one number, with plan and prior-period comparisons beside it Components: `Kpi`, `KpiGrid`, `NumberMorph`.
5. **kpis** (required) — Every committed metric against plan, with the gaps marked Components: `Table`, `ProgressBars`, `KpiGrid`.
6. **chart** (required) — Where the result came from: by segment, region, product or a price/volume/mix bridge Components: `BarChart`, `Sankey`, `StreamGraph`, `Callout`.
7. **chart** (optional) — The quarter in the context of the last four to eight quarters, against the target line Components: `LineChart`, `AreaChart`, `NumberMorph`.
8. **comparison** (required) — What worked and what held us back, each with its cause Components: `Comparison`.
9. **quote** (optional) — One customer or field voice that explains a result Components: `Testimonial`, `Quote`.
10. **kpis** — What next quarter already looks like: pipeline, backlog, bookings, coverage Components: `KpiGrid`, `Funnel`, `ProgressRings`, `Table`.
11. **timeline** (required) — The priorities and milestones for next quarter, each with an owner and a date Components: `Roadmap`, `Timeline`, `Checklist`.
12. **chart** — Guidance or forecast for the period, and what has to be true to hit it Components: `BarChart`, `Kpi`, `WhatIfSlider`, `Gauge`.
13. **closing** (required) — The decisions or help needed from this room, each specific enough to say yes or no to Components: `GhostNumber`, `Eyebrow`, `Checklist`.

## Rules

- Lead with the answer: the second slide states how the quarter went against plan before any detail (Minto pyramid / BLUF).
- Every title is a finding as a sentence ("Southeast Asia grew 61% and now leads backlog"), never a topic ("Regional performance"). (checked: `title-is-sentence`)
- Every number has its source, period and status (audited, unaudited, preliminary) in the notes. (checked: `numbers-sourced`)
- Each headline metric is shown against plan and against the same period last year; a number with no comparison is not a result.
- Misses get the same prominence as beats: a missed metric is named in a title or the vs-plan table, never buried in a footnote.
- Every variance over ~5% gets a cause: price, volume, mix, timing, one-off or structural — and whether it repeats.
- One chart per slide, with the segment the title names highlighted. (checked: `one-chart-per-slide`)
- No more than 50 words on screen per slide; the detail lives in the notes and the appendix. (checked: `max-words-per-slide:50`)
- A metric keeps one name, one unit and one definition throughout; bookings, billings and revenue are never used interchangeably.
- Every next-quarter priority and every ask has an owner and a date.
- Report on what was promised last quarter: done, slipped (with the new date) or dropped (with why).
- The deck ends on the decisions or asks, each one answerable yes or no; not on "Thank you" or "Questions".
- Corporate or premium motion: count-up on the headline number, grow on bars, nothing looping behind numbers.

## Checks before you hand it over

- `text-fit`
- `contrast`
- `motion`
- `legibility`
- `numbers-sourced`
- `max-words-per-slide:50`
- `title-is-sentence`
- `one-chart-per-slide`

## Review against

- Does the audience know, by slide 2, whether the quarter was good or bad against plan and the one idea to take away?
- Read only the titles in order: do they form an argument (result → why → what we learned → what next → decisions) rather than a list of topics?
- Is every headline number shown against plan and against the prior year, with the deltas labelled?
- Are the misses as visible as the beats, each with a cause and a recovery?
- Is the biggest variance explained as price, volume, mix, timing or one-off, and is it clear whether it repeats?
- Does the deck show leading indicators (pipeline, backlog, bookings) so next quarter is forecastable, not just this quarter's history?
- Are metric names and definitions consistent across slides (no revenue/bookings slippage, no unit changes)?
- Does it end with specific decisions or asks, each with an owner, an amount or date, and the consequence of not deciding?
- Could each slide be understood in 15 seconds from its title and one visual?

## Look

Suggested themes: solstice, corporate, swiss; motion personality: corporate. The user's brand always wins.

## Files

- [references/metrics-and-definitions.md](https://openslides.dev/studio/llms/kits/references/metrics-and-definitions.md) — read when you need it
- [references/variance-narrative.md](https://openslides.dev/studio/llms/kits/references/variance-narrative.md) — read when you need it
- [examples/01-answer.tsx](https://openslides.dev/studio/llms/kits/examples/01-answer.tsx) — an example slide in the OpenSlides dialect
- [examples/02-vs-plan.tsx](https://openslides.dev/studio/llms/kits/examples/02-vs-plan.tsx) — an example slide in the OpenSlides dialect
- [examples/03-drivers.tsx](https://openslides.dev/studio/llms/kits/examples/03-drivers.tsx) — an example slide in the OpenSlides dialect
- [examples/04-decisions.tsx](https://openslides.dev/studio/llms/kits/examples/04-decisions.tsx) — an example slide in the OpenSlides dialect

## With OpenSlides

With the OpenSlides MCP server connected, `use_kit` with `id: "quarterly-business-review"` attaches this kit to the deck folder, so the studio's agent follows it too. Decks are folders (`deck.json` + `slides/<id>.tsx`); see llms.txt at the studio's root.
