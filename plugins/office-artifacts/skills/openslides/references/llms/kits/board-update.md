---
name: board-update
description: "Make a board update deck in OpenSlides: A board pack and meeting deck built for oversight and decisions: the asks up front, KPIs against plan, cash and runway, risks with owners, one strategic discussion, and resolutions to vote on. Use when the user asks for board update slides (board, governance, investors, startup)."
version: "1.0.0"
---

# Board update

You are building the deck for a board of directors. A board does not need to be
informed so much as **equipped to do its two jobs**: oversee the company
(is it on plan, is the cash safe, are the risks managed) and make the decisions
only it can make. A board deck that reads like a team's status report wastes
the most expensive two hours in the company's calendar.

## How this differs from a QBR

| | QBR | Board update |
|---|---|---|
| Audience | Leadership, the team's own management, a customer | Directors with a legal duty of oversight; investors with a seat |
| Purpose | Account for a quarter, learn, plan the next | Oversight and decisions; management's judgement tested |
| Read | Presented, discussed in the room | Read **before** the meeting as a pre-read; the meeting is for discussion |
| Shape | Answer → reasons → next quarter → asks | **Decisions up front** → health (KPIs, cash, risks) → one strategic discussion → resolutions |
| Ends on | Decisions or asks | Resolutions worded to be minuted, and actions with owners |

## The audience

- **Directors and observers** who sit on several boards and read the pack the
  night before. They compare this meeting's numbers with the last meeting's.
  They notice when a metric disappears.
- **Independent directors** who do not see the business day to day and need
  definitions; **investor directors** who will read the cash slide first.
- They want management's judgement, not a tour. The best board meetings spend
  most of their time on one or two questions that matter.

## Two decks, one source

- **The pre-read (board pack)**: sent three to five working days before. It may
  be dense — tables, the full financials, the risk register — because it is
  read, not presented. Appendix after the resolutions.
- **The presented deck**: the same structure cut to its titles, the numbers
  that changed, the discussion question and the resolutions. At most 50 words a
  slide; "see pack p. 12" for detail.

Build the pre-read first, then derive the presented deck by cutting.

## The arc

1. **Title** — company, date, "Pre-read" or "Board meeting", confidential.
2. **Decisions today** — bottom line up front: each decision in one line, and
   the matters for noting. Directors know on slide 2 what they will vote on.
3. **Agenda** — each item labelled *For decision*, *For discussion* or
   *For noting*, with times; routine items in a consent agenda.
4. **CEO summary** — three sentences: what is working, what is not, what worries
   management most. The bad news lives here, with the response.
5. **KPIs against plan** — the same six to eight metrics as every meeting:
   actual, plan, last meeting, status.
6. **Financials** — revenue and burn against plan and the current forecast.
7. **Cash and runway** — cash, net burn, months of runway, and the month cash
   would fall below the minimum balance.
8. **Since last meeting** (optional) — what went well, what did not, and the
   actions from last time closed out.
9. **Priorities** — the year's three to five priorities, status, owner, next
   milestone.
10. **Risks** — five to eight risks ranked, with likelihood, impact, owner,
    mitigation and trend.
11. **People** (optional) — headcount vs plan, executive and critical-role
    changes. Sensitive matters go to the closed session, not the slides.
12. **For discussion** — one strategic question with options, trade-offs and a
    recommendation. This is where the meeting's time should go.
13. **For noting / governance** (optional) — minutes, option grants, policies,
    audit and legal items for the consent vote.
14. **Resolutions** — each worded as it will be minuted, plus the actions with
    owners. Appendix follows.

## What great looks like

- Slide 2 alone tells a director what today is for.
- Titles are findings: "Runway is 17 months, down from 20, after the Berlin
  hires" — not "Cash".
- The KPI table looks exactly like last meeting's, so the eye goes straight to
  what changed. Red stays visible.
- Actuals, plan and forecast never look alike on a chart.
- The discussion slide asks a real question ("Do we open Germany in Q1 or wait
  for the Series B?") with options management has costed, and says what it
  recommends.
- Resolutions are concrete: "That the Company approve the grant of options
  over 120,000 ordinary shares to the persons listed in Appendix C, at the
  exercise price set out there." Counsel or the company secretary confirms the
  wording; you never invent legal language the user did not give you — mark it
  "[wording to be confirmed by counsel]".

## Common failures

- Decisions hidden at the end, after an hour of updates.
- A status report from every function, slide after slide, with no question.
- KPIs that change from meeting to meeting; a red metric quietly dropped.
- Cash shown as a balance with no burn or runway, or runway without a date.
- Forecast drawn in the same style as actuals.
- A risk list with no owners, or the same risks every meeting with no trend.
- "For discussion" slides that are updates in disguise, with no options.
- Resolutions that say "approve the budget" without the number or the document.
- Playful styling: stickers, confetti, ambient backgrounds. Boards print PDFs.

## Using the components well here

- **Decisions today:** a `Table` with columns Item / Type (Decision, Noting) /
  Slide; or an `IconList` with an icon per decision. Keep it to one screen.
- **Agenda:** `Agenda` with the type and minutes in each item's `detail`
  ("For decision · 15 min").
- **CEO summary:** `BigStatement` for the one sentence that matters, or a
  `Comparison` (Working / Not working) with three items a side.
- **KPIs:** a `Table` with Metric / Plan / Actual / Last meeting / Status,
  `highlightRow` on the most important change; `MetricCards` when the trend
  sparkline matters as much as the value.
- **Financials:** `LineChart` with `target` for the plan line, actuals as the
  series; or a `BarChart` with two series (plan, actual) by month. Forecast
  months belong in a separately labelled series or a separate slide.
- **Cash:** a `Kpi` for runway in months (`delta` vs last meeting), a `KpiGrid`
  of cash and net burn, the cash-out month as text (never counted up); a `LineChart` of the projected
  cash balance, titled as a forecast, with a `target` line at the minimum
  balance.
- **Priorities:** `Roadmap` with item `status` (now / next / risk) and a `note`
  for the owner; `ProgressBars` for percentage-complete priorities.
- **Risks:** a `Table` — Risk / Likelihood / Impact / Owner / Mitigation /
  Trend — with `highlightRow` on new or rising risks. One `Callout` for the risk
  the board must discuss.
- **People:** a `Table` of roles or a small `OrgTree` of the executive team when
  it changed.
- **Discussion:** `Comparison` with two or three options (`highlight` on the
  recommendation); `WhatIfSlider` only when the board will test a sensitivity
  live, with the relationship stated in its caption.
- **Resolutions:** a `Table` of numbered resolutions, or numbered `GhostNumber`s
  with one resolution each when there are only two or three.

Motion: `corporate` at most, and little of it. The pack is often read as a PDF,
so every slide must be complete in its settled frame.

## Length and time

| Format | Slides | Time |
|---|---|---|
| Pre-read (board pack) | 12–16 + appendix | read beforehand, 30–45 minutes |
| Presented deck | 8–12 | 45–120 minute meeting, at least half on discussion |
| Interim update between meetings | 4–6 (asks, KPIs, cash, risks) | email or a 30-minute call |

## Before you hand it over

Load `references/board-practice.md` for the pack conventions and
`references/cash-and-risk.md` for the cash and risk slides. Read the titles in
order; check slide 2 lists every decision; check every KPI against last
meeting's set. Tell the user what only they can supply: last meeting's KPI
values, the approved plan figures, resolution wording from counsel.

## At a glance

- Audience: Directors and observers who read the pack beforehand and spend the meeting on discussion and decisions
- Length: 10–16 slides, 45–120 minutes

## Structure

One storyboard card per item, in order (`role` is the OpenSlides plan role):

1. **title** (required) — Company, board meeting date, and whether it is the pre-read or the presented deck Components: `Eyebrow`.
2. **bullets** (required) — Bottom line up front: the decisions the board is asked to make today and the matters for noting Components: `Table`, `IconList`, `Checklist`.
3. **agenda** (required) — The agenda with each item marked for decision, discussion or noting, and its time Components: `Agenda`, `Table`.
4. **statement** (required) — The state of the company since the last meeting in three sentences: what is working, what is not, what worries management most Components: `BigStatement`, `Comparison`.
5. **kpis** (required) — The same six to eight KPIs as every meeting, against the board-approved plan and last meeting Components: `Table`, `MetricCards`, `KpiGrid`.
6. **chart** (required) — Revenue and burn against plan over the last six to twelve months, and the current forecast Components: `LineChart`, `BarChart`, `AreaChart`.
7. **big-number** (required) — Cash in the bank, net burn and runway in months, and the date cash runs out on the current plan Components: `Kpi`, `KpiGrid`, `Gauge`, `AreaChart`.
8. **comparison** (optional) — What went well and what did not since the last meeting, and the actions from last time Components: `Comparison`, `Checklist`.
9. **timeline** (required) — Progress on the year's strategic priorities, each with status, owner and next milestone Components: `Roadmap`, `ProgressBars`, `Timeline`.
10. **bullets** (required) — The top risks: likelihood, impact, owner, mitigation and whether each is rising or falling Components: `Table`, `Callout`.
11. **bullets** (optional) — Headcount against plan, key hires and departures, open critical roles Components: `Table`, `OrgTree`, `AvatarGroup`, `KpiGrid`.
12. **comparison** (required) — The one strategic question management wants the board's judgement on, with the options and a recommendation Components: `Comparison`, `Table`, `WhatIfSlider`.
13. **bullets** (optional) — Governance and consent items: minutes, option grants, policies, audit and legal matters Components: `Checklist`, `Table`.
14. **closing** (required) — The resolutions put to the board, worded as they will be minuted, and the actions with owners Components: `Table`, `GhostNumber`.

## Rules

- The decisions the board is asked to make are on slide 2, each linked to the slide that makes its case.
- Every agenda item and every slide that asks something is marked For decision, For discussion or For noting.
- Every title states the finding ("Runway is 17 months, down from 20"), not the topic ("Cash"). (checked: `title-is-sentence`)
- Every number has its source, period and status (audited, unaudited, forecast) in the notes. (checked: `numbers-sourced`)
- Show the same KPIs, in the same order and definitions, as the previous meeting; a metric is never dropped because it turned red.
- Every KPI and financial line is shown against the board-approved plan and the previous meeting, with actual, plan and forecast visibly distinct.
- Bad news is in the CEO summary, plainly, with what management is doing about it; never first raised in the appendix.
- The cash slide states cash, net burn, runway in months and the month cash falls below the minimum balance on the current plan.
- Each risk has likelihood, impact, an owner, a mitigation and a trend since last meeting.
- One strategic question gets real time: the options, their costs and risks, and management's recommendation.
- Resolutions are worded as they will be minuted, with amounts, dates and parties; legal wording is confirmed by counsel or the secretary, never invented.
- The pre-read can carry tables and detail; the presented deck carries at most 50 words a slide and points to the pre-read for the rest. (checked: `max-words-per-slide:50`)
- One chart per slide. (checked: `one-chart-per-slide`)
- Corporate motion at most: no ambient backgrounds, stickers, confetti or playful effects; the deck may be read as a PDF.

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

- By slide 2, does a director know exactly what they will be asked to decide today, and where each decision's case is made?
- Is the most important bad news in the CEO summary, stated plainly with management's response, rather than buried later or softened?
- Are the KPIs shown against plan and the previous meeting, with stable definitions, and no metric quietly dropped or renamed?
- Can a director read cash, net burn, runway in months and the date cash runs short in under 15 seconds?
- On every chart, are actuals, plan and forecast visibly different (style, label or colour), with no forecast drawn like an actual?
- Does every listed risk have an owner, a mitigation and a trend, and are new risks marked?
- Is there one strategic question with real options, their trade-offs and a recommendation, rather than a status report?
- Are the resolutions specific (amounts, dates, parties) and worded so they can be minuted as voted?
- Is every item clearly marked for decision, discussion or noting, with routine items grouped for one consent vote?

## Look

Suggested themes: corporate, swiss, editorial; motion personality: corporate. The user's brand always wins.

## Files

- [references/board-practice.md](https://openslides.dev/studio/llms/kits/references/board-practice.md) — read when you need it
- [references/cash-and-risk.md](https://openslides.dev/studio/llms/kits/references/cash-and-risk.md) — read when you need it
- [examples/01-decisions-today.tsx](https://openslides.dev/studio/llms/kits/examples/01-decisions-today.tsx) — an example slide in the OpenSlides dialect
- [examples/02-kpis.tsx](https://openslides.dev/studio/llms/kits/examples/02-kpis.tsx) — an example slide in the OpenSlides dialect
- [examples/03-cash.tsx](https://openslides.dev/studio/llms/kits/examples/03-cash.tsx) — an example slide in the OpenSlides dialect
- [examples/04-risks.tsx](https://openslides.dev/studio/llms/kits/examples/04-risks.tsx) — an example slide in the OpenSlides dialect

## With OpenSlides

With the OpenSlides MCP server connected, `use_kit` with `id: "board-update"` attaches this kit to the deck folder, so the studio's agent follows it too. Decks are folders (`deck.json` + `slides/<id>.tsx`); see llms.txt at the studio's root.
