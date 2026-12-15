---
name: investor-pitch
description: "Make an investor pitch deck in OpenSlides: A seed-to-Series-A pitch that earns a second meeting: problem, insight, product, traction, market, model, team and a specific ask. Use when the user asks for investor pitch slides (fundraising, startup, seed, series-a)."
version: "1.0.0"
---

# Investor pitch

You are building a deck whose only job is to **get the next meeting**. Nobody
invests from a deck; they decide whether to spend another hour. Every slide
either makes that hour feel worth it or gives a reason to pass.

## The audience

- **A partner or associate reading alone**, often on a phone, before or instead
  of the meeting. Studies of how investors read decks (DocSend's yearly pitch
  deck reports) keep finding the same thing: a few minutes per deck, and most
  of it on the traction, team and ask slides. Write so the deck works without a
  speaker.
- **The same person in a 20–30 minute meeting**, where you talk and the slides
  carry the evidence. The notes hold what you say; the slide holds the proof.
- They see dozens of decks a week. They pattern-match fast. Plain beats clever.
  They are looking for one reason to say yes and checking for reasons to say no.

## The arc

Problem → insight → product → proof → size → why you → the ask.

1. **Title.** Name, and what the company does in one line a stranger could
   repeat ("Payroll for restaurants that pays staff the day they work").
   Not a tagline, not a mission.
2. **Problem.** The pain as the customer lives it: who, how often, what it
   costs. A real customer's words beat your description. If one number makes it
   concrete (hours a week, dollars a month, error rate), give it its own slide.
3. **Insight / why now.** What changed (a cost curve, a regulation, a platform,
   a behaviour) that makes this solvable now and that incumbents are badly
   placed to exploit. This is the slide that separates a company from an idea.
4. **Product.** How it works in three steps, in the product's own screens. Show
   the moment the customer gets value, not the settings page.
5. **Traction.** One chart of the metric that matters at your stage, per
   period, latest value labelled. Then two to four supporting numbers that prove
   the growth is healthy (retention, payback, margin, conversion).
6. **Customer voice.** Optional, but strong: one real customer, a real result.
7. **Market.** Bottom-up: number of buyers × what they pay a year. Show the
   arithmetic. A top-down "1% of $50B" is read as a sign you have not done the
   work.
8. **Competition.** The real alternatives, including spreadsheets, agencies and
   doing nothing. Say where you win and, briefly, where you do not yet.
9. **Business model.** Who pays, how much, how often; unit economics as they are
   today, not as they will be.
10. **Team.** Why these people win this market: the earned insight, the
    relevant thing they built or sold before. Roles and one line each. Logos of
    former employers are decoration unless they explain the edge.
11. **Use of funds / milestones.** What the round buys, as dated milestones,
    ending at the proof the next round will need to see.
12. **The ask.** Amount, runway in months, and the milestone it funds. Close on
    it; do not close on "Thank you".

Ten to fourteen slides. Ten to twenty minutes of talking. If a slide could be
cut without the argument breaking, cut it.

## What great looks like

- **The titles alone are the pitch.** Read them in order and you have the
  whole case: "Restaurants lose 6 hours a week to payroll" → "Instant pay is now
  cheap enough to give away" → "Owners run payroll from the till in 3 taps" →
  "Revenue grew 22% a month for 9 months" → … → "We are raising $3M for 24
  months, to reach $2M ARR". Use `title-is-sentence` and fix every label title.
- **One idea, one visual, per slide.** A traction slide is one `LineChart` with
  the latest value at the line's end, not a chart plus a KPI grid plus a quote.
- **Numbers are exact and dated.** "$84k MRR, September 2026" not "~$80k".
  The source and date go in the notes (`numbers-sourced`).
- **Restraint in motion.** `premium` personality. `count-up` on the traction
  number and the ask, `draw` on the main line, a single `words` build on the
  problem statement. No backgrounds behind data.

## Common failures (look for these in your own draft)

- A title slide with a tagline and no description of what the company does.
- "Problem" slides that describe a market trend rather than a person's pain.
- Cumulative charts ("total users to date") that always go up and hide churn.
- Five metrics of equal weight; the investor cannot tell which one matters.
- A market slide with three nested circles (TAM/SAM/SOM) and no arithmetic.
- A competition 2×2 whose axes were chosen so you are alone top-right.
- A team slide of headshots and logos with no reason they will win.
- A financial projection hockey-stick with no stated assumptions.
- Ending on "Thank you / Questions?" instead of the ask.
- Invented quotes, logos or results. If the user has none, leave a clearly
  marked placeholder and say so in your reply.

## Using the components well here

- **Problem:** `BigStatement` with the cost phrase in `emphasis`, or `Quote`
  with a real customer's words and `emphasis` on the painful phrase. One
  `ScribbleHighlight` is fine for the single phrase to remember; never two.
- **Cost of the problem:** `Kpi` alone on the slide with a `caption` saying how
  it was measured; `IconGrid` when it is a share ("7 in 10 owners…").
- **Product:** `Steps` (three items, `variant: "row"`) beside a `DeviceMockup`
  with the user's real screenshot. `DashboardScreen` only when there is no
  screenshot yet — and then say it is a mock-up in the notes.
- **Traction:** `LineChart` with `endLabels` and `dots`; `target` for a plan
  line if they have one. `LineRace` when telling the growth as it happened is
  part of the pitch (meeting, not reading). `BarChart` for monthly revenue bars
  with the latest month in `highlight`.
- **Healthy growth:** `KpiGrid` of 2–4 items, each with a `delta` and a label
  that defines the metric ("Net revenue retention, trailing 12 months").
- **Market:** `Kpi` for the result plus a `Table` (or a `caption`) showing
  buyers × price; never a donut of TAM/SAM/SOM.
- **Competition:** `Comparison` with two or three columns (you, the incumbent,
  doing nothing), or a `Table` with 3–5 honest criteria and `highlightColumn`
  on yours.
- **Team:** `AvatarGroup` with `layout: "list"` and roles that say what each
  person did before that matters here. `OrgTree` only past ~8 people.
- **Milestones:** `Timeline` of 3–5 dated items; `Donut` of use of funds only if
  the split is a decision the investor should see.
- **The ask:** a `Kpi` for the amount (`count-up`), one line of runway and
  milestone beneath, and nothing else on the slide.

## Length and time

| Format | Slides | Time |
|---|---|---|
| Send-ahead / read alone | 10–12 | under 3 minutes to read |
| First meeting | 12–14 | 10–20 minutes of talk, the rest questions |
| Demo day / 3-minute pitch | 6–8 (problem, insight, product, traction, market, team, ask) | 2–3 minutes |

For a demo-day cut, merge insight into problem and market into traction.

## Before you hand it over

Run the checks. Then read the titles in order out loud. Then answer the rubric
yourself, and say in your reply which rubric items you could not satisfy from
the user's material (missing traction, no real customer quote, no team detail),
so they know what to bring.

## At a glance

- Audience: Investors in a first meeting of 20–30 minutes, or reading the deck alone in under three minutes
- Length: 10–14 slides, 10–20 minutes

## Structure

One storyboard card per item, in order (`role` is the OpenSlides plan role):

1. **title** (required) — Company name and what it does in one plain line a stranger could repeat Components: `Eyebrow`, `LogoReveal`.
2. **statement** (required) — The problem, stated as the customer lives it, with who has it and what it costs them Components: `BigStatement`, `Quote`, `ScribbleHighlight`.
3. **big-number** — How big the pain is for one customer: hours, money or risk, as one sourced number Components: `Kpi`, `IconGrid`, `CounterRoll`.
4. **statement** (required) — The insight or why now: what changed that makes this solvable today, and that incumbents are not set up to exploit Components: `BigStatement`, `Callout`.
5. **steps** (required) — The product: how it works in three steps, shown in the product's own screens where possible Components: `Steps`, `DeviceMockup`, `DashboardScreen`, `FlowDiagram`.
6. **chart** (required) — Traction: the one growth metric that matters at this stage, over time, with the latest value labelled Components: `LineChart`, `LineRace`, `BarChart`, `AreaChart`.
7. **kpis** — Proof the growth is healthy: retention, payback, margin or conversion — the two to four numbers behind the chart Components: `KpiGrid`, `MetricCards`, `ProgressRings`.
8. **quote** (optional) — A real customer saying, in their words, what changed for them Components: `Testimonial`, `Quote`, `LogoRow`.
9. **big-number** (required) — The market, sized bottom-up: customers × price = a number you can defend line by line Components: `Kpi`, `KpiGrid`, `Table`.
10. **comparison** (required) — Competition and alternatives, including doing nothing, and the one axis where you win Components: `Comparison`, `Table`.
11. **kpis** — Business model: who pays, how much, how often, and the unit economics today Components: `KpiGrid`, `Table`, `PricingTable`.
12. **bullets** (required) — The team: why these people win this market — the earned insight, not the logos Components: `AvatarGroup`, `IconList`, `OrgTree`.
13. **timeline** (required) — What this round buys: the milestones it reaches and when, ending at the proof the next round needs Components: `Timeline`, `Roadmap`, `Donut`.
14. **closing** (required) — The ask: amount, instrument if set, runway in months, and the milestone it funds Components: `Kpi`, `Donut`, `Eyebrow`.

## Rules

- The title slide says what the company does in one plain line with no jargon; a stranger should be able to repeat it.
- Every slide title is a full-sentence claim ("Customers stay: 118% net revenue retention"), not a label ("Traction"). (checked: `title-is-sentence`)
- Every number has its source and date in the speaker notes; a projection says it is a projection and from what assumptions. (checked: `numbers-sourced`)
- No slide over 40 words on screen; the deck must read in under three minutes without a speaker. (checked: `max-words-per-slide:40`)
- At most one chart per slide, and its title states what the chart proves. (checked: `one-chart-per-slide`)
- Never chart cumulative totals for traction; chart the monthly or weekly value so slowdowns are visible.
- Size the market bottom-up (number of buyers × annual price) and show the arithmetic; never "1% of a $50B market".
- Name real alternatives, including spreadsheets and doing nothing; no 2×2 that puts you alone in the top-right.
- The ask states the amount, the months of runway and the milestones it reaches; "raising a seed round" is not an ask.
- Quotes, logos and case results come from real, consenting customers; leave a placeholder and say so rather than invent one.
- Lead with the metric that fits the stage: pre-revenue shows usage or pilots; seed shows revenue growth and retention; Series A shows efficiency (payback, burn multiple).
- Motion is for emphasis only: count-up on the traction number and the ask, a draw on the main chart; no ambient loops behind data.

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

- Read only the slide titles in order: do they tell the whole investment case — problem, insight, product, proof, market, team, ask — as an argument?
- After the first two slides, could a stranger say what the company does and for whom in one sentence?
- Is there a concrete reason this is possible or urgent now (a cost curve, a regulation, a platform shift), not just 'the market is big'?
- Does the traction chart show a per-period metric with labelled axes and a dated latest value, rather than a cumulative or unlabelled curve?
- Can you reproduce the market size from the numbers on the slide or in the notes?
- Does the competition slide name real alternatives and say plainly where the company is weaker as well as stronger?
- Does the team slide say why these people in particular will win this market?
- Is the ask specific: amount, runway, milestones, and what the next round will need to see?
- Could an investor skimming for 10 seconds per slide get each slide's point from its title and one visual?

## Look

Suggested themes: swiss, editorial, noir; motion personality: premium. The user's brand always wins.

## Files

- [references/metrics-and-market.md](https://openslides.dev/studio/llms/kits/references/metrics-and-market.md) — read when you need it
- [references/what-investors-look-for.md](https://openslides.dev/studio/llms/kits/references/what-investors-look-for.md) — read when you need it
- [examples/01-problem.tsx](https://openslides.dev/studio/llms/kits/examples/01-problem.tsx) — an example slide in the OpenSlides dialect
- [examples/02-traction.tsx](https://openslides.dev/studio/llms/kits/examples/02-traction.tsx) — an example slide in the OpenSlides dialect
- [examples/03-market.tsx](https://openslides.dev/studio/llms/kits/examples/03-market.tsx) — an example slide in the OpenSlides dialect
- [examples/04-ask.tsx](https://openslides.dev/studio/llms/kits/examples/04-ask.tsx) — an example slide in the OpenSlides dialect

## With OpenSlides

With the OpenSlides MCP server connected, `use_kit` with `id: "investor-pitch"` attaches this kit to the deck folder, so the studio's agent follows it too. Decks are folders (`deck.json` + `slides/<id>.tsx`); see llms.txt at the studio's root.
