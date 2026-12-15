---
name: sales-deck
description: "Make a sales deck deck in OpenSlides: A buyer-centred sales deck for one account: the change in their world, what we heard, the outcome they want, how we get them there, proof from customers like them, price, and a dated plan to decide. Use when the user asks for sales deck slides (sales, b2b, proposal, discovery)."
version: "1.0.0"
---

# Sales deck

You are building a deck that helps **one buying group at one account decide to
move forward**. The most common failure in sales decks is that they are about
the seller: the logo wall, the company history, the feature tour. Buyers do not
buy a product; they buy a better version of their own situation, and they need
a story they can retell inside their company when you are not in the room.

## The audience

- **The champion**, who invited you and will carry the deck internally. They
  need it to make them look good in front of their boss.
- **The economic buyer** (often finance or a department head), who will skim it
  later, forwarded, without you. They look for: why change, why now, what it
  costs, what it returns, what could go wrong.
- **Evaluators and blockers** (IT, security, procurement, the team that will
  use it), each with a specific objection.
- A buyer typically talks to several vendors. Theirs is the deck that sounds
  most like the buyer's own words.

## The arc

The world changed → what that means for you → what we heard → where you want
to be → how we get you there → proof → what it costs and returns → the plan →
the decision today.

This follows the widely used "strategic narrative" shape for sales stories:
name a change in the world, show that it creates winners and losers, describe
the better future the buyer can reach, show what stands in the way and how you
remove it, and prove it with evidence (see `references/narrative-and-discovery.md`).

1. **Title.** Their name and their outcome: "Marlow Logistics: closing the
   month in three days". Your logo small, theirs first.
2. **What has changed.** A fact about their world they already half-believe:
   a regulation, a cost curve, a customer expectation. Sourced.
3. **Who wins.** Teams that adapt vs teams that wait. No product yet.
4. **What we heard.** Their goals, pains and the cost, in their words from
   discovery, attributed in the notes. This is the slide that earns the rest.
5. **The cost of waiting.** One number from their data (hours, money, risk per
   month), its inputs visible.
6. **Where you want to be.** The outcome as a measurable future state.
7. **How we get you there.** Three or four capabilities, each answering
   something from slide 4. Real product screens.
8. **Proof.** A customer like them, a measured result, in their words.
9. **Options** (optional). Doing nothing, building it, a competitor, you —
   compared fairly on what this buyer cares about.
10. **Investment.** Price, what is included, and the return on their numbers.
11. **Mutual plan.** Dated steps with an owner on both sides, to first value.
12. **The next step.** One decision with a date.

Eight to fourteen slides; fifteen to forty-five minutes, at least half of it
conversation. Detail that only some readers need (security, integrations,
full pricing, implementation) goes to an appendix after the close.

## What great looks like

- **It could only be for this account.** Their name, their numbers, their
  words. Swap the logo for another prospect's and the deck stops making sense.
- **The titles retell the deal.** "Freight invoices now arrive in 14 formats"
  → "Your team keys 2,300 invoices a month by hand" → "Close in three days, not
  nine" → "Tessel reads every format and posts to NetSuite" → "Harbourline cut
  its close to four days in one quarter" → "$93k a year back, on your numbers"
  → "Live on 1 December if we agree scope by 14 October".
- **Features answer needs.** Each capability slide points back to a line in
  "what we heard".
- **The money is checkable.** Price and return show their inputs, so finance
  can redo the sum.
- **It ends on a date.** The close asks for one decision and names when.

## Common failures

- Opening with "About us": founding year, offices, logo wall, awards.
- Generic pains ("data silos", "manual processes") that the buyer never said.
- A feature tour in the product's menu order.
- Proof from customers unlike the buyer, or results with no period or method.
- ROI with hidden assumptions, or a single dramatic number from a vendor study.
- Disparaging competitors, or claiming "no one else does this".
- A pricing slide with every plan when only one fits.
- Ending on "Questions?"; no plan, no owner, no date.
- Invented quotes, logos or customer results. If the user has no reference
  customer, leave a marked placeholder and say so.

## Using the components well here

- **Shift:** `BigStatement` with the change in `emphasis`; or one `LineChart`
  of the trend with its source in the caption.
- **Stakes and options:** `Comparison` with two or three columns (`tone`
  good/bad/neutral); a `Table` with 3–5 criteria the buyer named and
  `highlightColumn` on the option you recommend.
- **What we heard:** `IconList` (3–4 items, `iconStyle: "chip"`), each item a
  short quote-like line in their words; a `Quote` when one sentence from the
  champion says it all.
- **Cost of waiting:** `Kpi` with the monthly or yearly cost and a `caption`
  showing the inputs; `WhatIfSlider` when the room will want to change an
  assumption (volume, hourly cost) live.
- **How:** `Steps` (3–4 items) beside a `DeviceMockup` with a real screenshot;
  `DashboardScreen` only as a labelled mock-up; `FlowDiagram` for an
  integration path (their systems by name).
- **Proof:** `Testimonial` with `metric` for one strong reference;
  `TestimonialCards` for two or three; `LogoConveyor` only with permission.
  `MetricCards` for results across customers, each with `note` saying how
  measured.
- **Investment:** `PricingTable` with only the plans that fit (one `featured`),
  or a `Table` of their quote; a `Kpi` for the annual return with assumptions in
  the caption.
- **Mutual plan:** a `Table` with columns When / Step / Owner (theirs) / Owner
  (ours), or a `Timeline` of 3–6 dated steps; `ProgressSteps` to show where the
  deal is now.
- **Next step:** one large title; a `Checklist` only when the decision has 2–4
  explicit parts.

## Presented vs leave-behind

The presented version is sparse (≤ 35 words a slide) and the talk carries the
detail. The leave-behind is the same deck with fuller notes and an appendix,
because it will be forwarded. Write the notes so a reader without you gets the
argument. See `references/proof-roi-and-plan.md`.

## Before you hand it over

Run the checks. Read the titles in order as the economic buyer would. Answer
the rubric and tell the user what you could not tailor — missing discovery
notes, no reference customer, no quote — so they know what to gather before
the meeting.

## At a glance

- Audience: A buying group at one named account — a champion, an economic buyer and the people they must convince — in a 30–60 minute meeting, then forwarded internally without you
- Length: 8–14 slides, 15–45 minutes

## Structure

One storyboard card per item, in order (`role` is the OpenSlides plan role):

1. **title** (required) — The account's name and the outcome this conversation is about, not the vendor's tagline Components: `Eyebrow`, `LogoRow`.
2. **statement** (required) — The change in the buyer's world that makes the old way riskier every quarter, stated as a fact they will agree with Components: `BigStatement`, `LineChart`, `Kpi`.
3. **comparison** — What separates the companies adapting to the change from the ones that are not Components: `Comparison`, `Table`.
4. **bullets** (required) — What this account told us in discovery: their goals, their pains and the cost, in their own words Components: `IconList`, `Quote`.
5. **big-number** — What the status quo costs this account per month or year, from their own numbers Components: `Kpi`, `WhatIfSlider`, `KpiGrid`.
6. **statement** (required) — The outcome they want, stated as a measurable future state, before any feature appears Components: `BigStatement`, `ScribbleHighlight`.
7. **steps** (required) — How the product gets them to that outcome, as three or four capabilities each mapped to something they said Components: `Steps`, `DeviceMockup`, `DashboardScreen`, `FlowDiagram`.
8. **quote** (required) — A customer of similar size and industry, the result they measured, in their words Components: `Testimonial`, `TestimonialCards`, `LogoConveyor`.
9. **kpis** (optional) — Results across customers: two to four measured outcomes with how they were measured Components: `MetricCards`, `KpiGrid`.
10. **comparison** (optional) — The buyer's real options, including staying as they are and building it themselves, compared fairly on what they care about Components: `Comparison`, `Table`.
11. **kpis** — What it costs, what is included, and the return on their numbers Components: `PricingTable`, `Table`, `Kpi`.
12. **timeline** (required) — A dated plan from today to go-live, with an owner on both sides for every step Components: `Table`, `Timeline`, `ProgressSteps`.
13. **closing** (required) — The one decision or next step asked of this room today, with a date Components: `Eyebrow`, `Checklist`.

## Rules

- The buyer and their outcome are the subject of the deck; the vendor appears only from the 'how' slide on, and no 'About us' slide precedes it.
- The deck is for one named account: their name, their numbers, their words. A generic deck is a draft, not a finished sales deck.
- The 'what we heard' slide uses only what the buyer said, attributed in the notes; with no discovery notes, leave placeholders and ask the user.
- Every title is a full-sentence claim about the buyer's situation or outcome, not a label like "Our solution". (checked: `title-is-sentence`)
- At most 35 words on screen per slide; the presented deck must still make sense when the champion forwards it without you. (checked: `max-words-per-slide:35`)
- Every number has its source in the notes: the buyer's own data (who gave it, when), a named customer result, or a cited study. (checked: `numbers-sourced`)
- At most one chart per slide. (checked: `one-chart-per-slide`)
- Every capability shown answers something from 'what we heard'; capabilities with no stated need are cut or moved to an appendix.
- Proof comes from customers of similar size, industry or problem, with a measured result and its period; consent for names and logos noted.
- Return-on-investment figures show their inputs and assumptions, using the buyer's numbers; a range or a conservative case beats one optimistic number.
- Alternatives include doing nothing and building in-house; competitors are described fairly and checkably, never disparaged.
- The plan lists dated steps with an owner on the buyer's side and on ours, ending at go-live or first value.
- Close on one specific decision or next step with a date; never on "Questions?" or "Thank you".
- Corporate or premium motion: reveals in reading order, count-up on the cost and result numbers only; no ambient backgrounds behind content.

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

- Is the buyer, not the vendor, the subject of the first half — their world, their words, their outcome — with no product pitch before the outcome slide?
- Does the 'what we heard' slide use specific, attributable things this account said, rather than generic industry pains?
- Is there a concrete reason to change now — a shift in their world or a cost of waiting in their own numbers?
- Does every capability shown answer a need from discovery, with nothing shown just because the product has it?
- Is the proof from a customer like this one, with a measured result and its period, attributed and real?
- Could the buyer's finance team reproduce the price and return figures from the inputs on the slide or in the notes?
- Are the objections this buyer is likely to raise (price, timing, risk, an existing tool, security, approval) answered somewhere in the deck or its appendix?
- Is there a dated plan with owners on both sides, ending at first value?
- Does the deck end on one specific, dated decision or next step for this room?
- If the champion forwarded the deck to their CFO without a presenter, would each slide's point survive from its title and one visual?

## Look

Suggested themes: corporate, swiss, editorial; motion personality: corporate. The user's brand always wins.

## Files

- [references/narrative-and-discovery.md](https://openslides.dev/studio/llms/kits/references/narrative-and-discovery.md) — read when you need it
- [references/objection-handling.md](https://openslides.dev/studio/llms/kits/references/objection-handling.md) — read when you need it
- [references/proof-roi-and-plan.md](https://openslides.dev/studio/llms/kits/references/proof-roi-and-plan.md) — read when you need it
- [examples/01-heard.tsx](https://openslides.dev/studio/llms/kits/examples/01-heard.tsx) — an example slide in the OpenSlides dialect
- [examples/02-cost.tsx](https://openslides.dev/studio/llms/kits/examples/02-cost.tsx) — an example slide in the OpenSlides dialect
- [examples/03-proof.tsx](https://openslides.dev/studio/llms/kits/examples/03-proof.tsx) — an example slide in the OpenSlides dialect
- [examples/04-plan.tsx](https://openslides.dev/studio/llms/kits/examples/04-plan.tsx) — an example slide in the OpenSlides dialect

## With OpenSlides

With the OpenSlides MCP server connected, `use_kit` with `id: "sales-deck"` attaches this kit to the deck folder, so the studio's agent follows it too. Decks are folders (`deck.json` + `slides/<id>.tsx`); see llms.txt at the studio's root.
