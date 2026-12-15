---
name: case-study
description: "Make a customer case study deck in OpenSlides: A customer success story that a sceptical buyer believes: their context, the challenge in their words, what was done, results with baselines and honest attribution, their voice, and how to get the same. Use when the user asks for customer case study slides (case-study, customer-story, sales, marketing)."
version: "1.0.0"
---

# Customer case study

You are building a deck whose job is to make a **sceptical buyer believe a
result and picture it happening to them**. A case study is evidence, not
praise. Every buyer has seen "300% ROI" slides with no baseline; what sets a
case study apart is that the numbers survive a hard question and the customer
says it in their own words.

## The audience

- **A buyer comparing vendors**, usually forwarded the deck by a salesperson or
  shown it in a call. They are asking two questions: *is this real?* and *is
  this customer like us?* They will check the numbers against their own.
- **A conference audience**, often with the customer on stage. They want a
  story with a turn in it — the thing that nearly went wrong — and a lesson they
  can take home even if they never buy.
- **An internal team reviewing a win** (sales, product, customer success). They
  want what made it work and what to repeat; add what you would do differently.

In every case the customer will see the deck. Write nothing they have not
approved and would not say themselves.

## The arc

Situation → challenge → choice → action → result → voice → how to get the same.
This is the familiar Challenge–Solution–Results shape, with the STAR order
(situation, task, action, result) underneath it.

1. **Title.** The customer and the headline result: "Kestrel Logistics cut late
   deliveries by 38% in two quarters". The customer is the subject.
2. **Context.** Who they are, in the facts a look-alike buyer recognises:
   industry, size, sites, volume, what was at stake. Two to four facts.
3. **Challenge.** In the customer's words, attributed. Who felt it, how often.
4. **Cost of the status quo.** One measured number with its period. It is the
   baseline the result is measured against, so use the same unit.
5. **Why they chose.** Optional: what they actually considered — the status
   quo, building it themselves, other vendors — and what decided it, in their
   criteria.
6. **What was done.** Three to five steps: who did what, what the customer's own
   people did, and the hard part. The near-miss is what makes it credible.
7. **Timeline.** Optional: dated, from signature to first result to full result.
   Buyers use it to estimate their own time to value.
8. **The result.** Before → after: baseline, new value, period, method. One
   number, large.
9. **The result in detail.** A chart over time or by site, before and after on
   one axis, the go-live marked, so it is clearly not one lucky month.
10. **Also changed.** Optional: two to four supporting results, each labelled
    measured or estimated.
11. **Their voice.** A named person, their role, on what changed for them.
12. **If you want the same.** Optional: the conditions that made it work, the
    effort it took, the first step.
13. **Next step.** One action for this audience.

Eight to thirteen slides. A sales version is 6–8 (title, challenge, approach,
result, chart, voice, CTA); a conference version runs 12–15 minutes and can
hand the voice slide to the customer in person.

## What great looks like

- **The titles alone are the case study**: "Kestrel runs 140 vans out of 6
  depots" → "Dispatchers re-planned every route by hand each morning" → "Late
  deliveries cost them 1,900 failed drops a month" → … → "Late deliveries fell
  from 9.4% to 5.8% in two quarters". Fix every label title (`title-is-sentence`).
- **Every result has four parts**: baseline, new value, period, method — and
  the before and after are on the same basis. "Late deliveries: 9.4% → 5.8%
  (Q1 vs Q3 2026, share of drops outside the booked slot, from Kestrel's
  dispatch system)".
- **Attribution is honest.** One line says what else changed (a new depot
  opened, peak season, prices). A buyer trusts "we contributed to" with a
  reason more than "we caused" with none.
- **The customer's people are visible.** Their team did half the work; saying
  so makes the result look repeatable rather than heroic.
- **Calm motion.** `corporate` personality. The one moment of motion is the
  headline result: a `NumberMorph` from baseline to result, or a `count-up`. A
  `grow` on the before/after bars. Nothing ambient behind charts or quotes.

## Common failures (look for these in your own draft)

- The vendor as the hero: "Our platform delivered…" titles throughout.
- A result with no baseline ("38% fewer late deliveries" — from what?), no
  period, or a before and after measured differently (a bad month vs a good
  quarter).
- Rounding up: 37.6% becomes "nearly 40%"; a range becomes its top end.
- Estimates shown in the style of measurements ("$1.2M saved", estimated from a
  model the customer never saw).
- Sole credit for a result that coincided with other changes.
- A generic, anonymous quote ("Great partner!" — IT Manager). A quote without a
  name and role reads as invented, and often was.
- Logos, names or numbers the customer has not approved.
- A feature tour in the middle where the approach should be.
- No route for the viewer: the deck ends on "Thank you" with no next step.

## Using the components well here

- **Context:** `KpiGrid` of 2–4 facts about the customer (not results); a
  `WorldMap` when geography is the story (sites, routes); `ImageGrid` of their
  real sites or people, with permission.
- **Challenge:** `Quote` with `emphasis` on the painful phrase and `author` /
  `role` filled. `ScribbleHighlight` once, on the phrase to remember.
- **Cost:** `Kpi` with a `caption` saying how it was measured; `IconGrid` for a
  share ("1 in 11 drops was late").
- **Approach:** `Steps` with 3–5 items and `highlight` on the hard one;
  `FlowDiagram` when the change was to how work or data flows; `Hotspots` over a
  real site photo or screenshot to walk through what changed where.
- **Result:** `NumberMorph` with two `steps` (baseline, then result, each with a
  dated `label`) and `showDelta` — the signature slide of this kit. `BeforeAfter`
  or `PixelDissolve` when the change is visible (a site, a dashboard, a
  process board), with both pictures framed the same.
- **Result in detail:** `BarChart` with `series` for before and after per site or
  per month and `highlight` on the clearest case; `LineChart` with a `target`
  line or a labelled go-live point for a trend.
- **Supporting results:** `KpiGrid` with `delta` written as the change from the
  baseline ("from 9.4%") and labels that say "measured" or "est.".
- **Voice:** `Testimonial` with `metric` set to the result the person is talking
  about; `TestimonialCards` only for two or three different people.
- **Replicate:** `IconList` of three conditions; `Checklist` for "what you need
  to have in place".
- **CTA:** one line and a `ButtonRow` with one primary button. `LogoRow` of other
  customers only with permission from each.

## Length and time

| Use | Slides | Time |
|---|---|---|
| Sales: sent ahead or shown in a call | 6–8 | 3–5 minutes |
| Conference talk, customer co-presenting | 10–13 | 12–20 minutes |
| Internal win review | 8–11, plus "what we would do differently" | 10–15 minutes |

## Before you hand it over

Run the checks. Then go through every number on every slide and confirm it has
a baseline, a period, a method and an approval note (see
`references/results-integrity.md`). List in your reply every item still pending
customer approval and every result you could not give a baseline, so the user
knows exactly what to chase.

## At a glance

- Audience: Prospective buyers comparing vendors, a conference audience, or an internal team reviewing a win — all asking whether the result is real and whether it would happen for them
- Length: 8–13 slides, 5–20 minutes

## Structure

One storyboard card per item, in order (`role` is the OpenSlides plan role):

1. **title** (required) — The customer's name and the headline result in one line: who achieved what, by how much, in what time Components: `Eyebrow`, `LogoReveal`.
2. **statement** (required) — Who the customer is and the situation they were in: size, industry, what they do, what was at stake — the details a buyer uses to decide 'that is like us' Components: `BigStatement`, `KpiGrid`, `WorldMap`, `ImageGrid`.
3. **quote** (required) — The problem in the customer's own words, with who felt it and how often Components: `Quote`, `BigStatement`, `ScribbleHighlight`.
4. **big-number** (optional) — What the status quo was costing them, as one measured number with its period Components: `Kpi`, `IconGrid`, `CounterRoll`.
5. **comparison** (optional) — The alternatives they actually considered — including doing nothing or building it themselves — and the reason that decided it Components: `Comparison`, `Table`.
6. **steps** (required) — What was done, in three to five steps: who did what, the hard part, and what the customer's own team contributed Components: `Steps`, `FlowDiagram`, `Hotspots`, `DeviceMockup`.
7. **timeline** (optional) — The dated path from signature to first result to full result Components: `Timeline`, `TimelineScrubber`.
8. **big-number** (required) — The headline result as before → after: baseline, new value, the period, and how it was measured Components: `NumberMorph`, `Kpi`, `BeforeAfter`, `PixelDissolve`.
9. **chart** (required) — The result broken down or over time, so the audience can see it is not one lucky month Components: `BarChart`, `LineChart`, `AreaChart`.
10. **kpis** (optional) — Two to four supporting results, each with its baseline, labelled measured or estimated Components: `KpiGrid`, `MetricCards`, `ProgressRings`.
11. **quote** (required) — The customer, named and with their role, on what changed for them — ideally attached to the result Components: `Testimonial`, `Quote`, `TestimonialCards`.
12. **bullets** (optional) — What made it work and what a similar team would need — the conditions, the effort, the first step Components: `IconList`, `Checklist`, `Steps`.
13. **closing** (required) — One next step for this audience: talk to the team, see the pilot plan, read the full story Components: `Eyebrow`, `ButtonRow`, `LogoRow`.

## Rules

- The customer is the subject of the titles ("Kestrel cut late deliveries by 38%"); the product is the tool they used, not the hero.
- Every title is a one-sentence claim; read in order, the titles tell the whole story from challenge to result. (checked: `title-is-sentence`)
- Every result states its baseline, its new value, the period and how it was measured; the source and date go in the notes. (checked: `numbers-sourced`)
- Before and after use the same unit, the same length of period and the same definition; a chart shows them on one axis.
- Label every number as measured or estimated; an estimate states its method, and an uncertain result is a range, not a point.
- Round towards the conservative side and keep the customer's precision: 37.6% may be 37% or 38%, never 'about 40%'.
- Say what else changed in the same period (seasonality, prices, headcount, other projects); claim contribution, not sole cause, unless the customer measured against a control.
- Names, logos, quotes and every number are approved by the customer; record the approval (who, when) in the notes, or mark the item as pending.
- The challenge and the voice slides use the customer's own words, attributed to a named person with their role.
- The alternatives slide names what the customer really considered, including the status quo and building it themselves.
- At most one chart per slide, its title stating what it proves. (checked: `one-chart-per-slide`)
- No slide over 40 words on screen; the full story belongs in the notes and the written case study. (checked: `max-words-per-slide:40`)
- End on what a similar team would need and one next step, not on 'Thank you'.
- Motion serves the result: one before → after morph or count-up on the headline number; no ambient backgrounds behind charts or quotes.

## Checks before you hand it over

- `text-fit`
- `contrast`
- `motion`
- `legibility`
- `numbers-sourced`
- `max-words-per-slide:40`
- `title-is-sentence`
- `one-chart-per-slide`

## Review against

- Read only the titles in order: do they tell who the customer is, what hurt, what was done and what changed, with the customer as the subject?
- After the context slide, could a buyer tell whether this customer is like them (industry, size, situation)?
- Is the challenge in a named customer's own words, with who felt it and what it cost?
- Does every result show its baseline, new value, period and method, on the same basis before and after?
- Does the deck say what else changed in the period, and does it claim contribution rather than sole cause where that is all the evidence supports?
- Are estimates labelled as estimates with their method, and uncertain results shown as ranges?
- Is there an approved quote from a named person with their role, and does it speak to the result?
- Do the notes record customer approval for the names, logo, quotes and numbers shown, or mark them pending?
- Does the deck tell a viewer what it would take to get the same result and what the one next step is?

## Look

Suggested themes: editorial, corporate, swiss; motion personality: corporate. The user's brand always wins.

## Files

- [references/customer-interview.md](https://openslides.dev/studio/llms/kits/references/customer-interview.md) — read when you need it
- [references/results-integrity.md](https://openslides.dev/studio/llms/kits/references/results-integrity.md) — read when you need it
- [examples/01-challenge.tsx](https://openslides.dev/studio/llms/kits/examples/01-challenge.tsx) — an example slide in the OpenSlides dialect
- [examples/02-result.tsx](https://openslides.dev/studio/llms/kits/examples/02-result.tsx) — an example slide in the OpenSlides dialect
- [examples/03-by-depot.tsx](https://openslides.dev/studio/llms/kits/examples/03-by-depot.tsx) — an example slide in the OpenSlides dialect
- [examples/04-voice.tsx](https://openslides.dev/studio/llms/kits/examples/04-voice.tsx) — an example slide in the OpenSlides dialect

## With OpenSlides

With the OpenSlides MCP server connected, `use_kit` with `id: "case-study"` attaches this kit to the deck folder, so the studio's agent follows it too. Decks are folders (`deck.json` + `slides/<id>.tsx`); see llms.txt at the studio's root.
