# Anonymous replay of local agent studies

This directory releases **descriptive aggregates and a reanalysis script** from several earlier, fixed-task agent evaluations. `python3 evaluations/methods/replay.py` checks denominators and prints the released comparisons. It does not invoke an agent, reconstruct responses, rerun judges, or reproduce the original tasks. The source runs and graders remain in an ignored local directory and are not distributable here. No task prompts, source snapshots, session records, private paths, repository identities or case identifiers are included.

## Schedule and outcome definitions

- **Four-way:** ten tasks, one run per task per arm, 40 completed and graded sessions. Arms were default instructions, added role instructions, added shared skill catalog, and both additions. Text means cover eight answers per arm; two repairs per arm are pass/fail. One role run preceded the full matrix, so its execution order was not fully rotated.
- **Skill-source ablation:** six tasks, two repeats per arm, reversed arm order in the second repeat. Arms offered neither skill source, a shared catalog, local skills, or both. Each arm has 12 graded runs. Text means cover eight answers per arm. The separate example diagnostic used eight runs per condition and is excluded from main counts; its changed input overlaps a study input.
- **Top routing:** six tasks, one run per arm in each of two reversed-order rounds. The added route was placed in the README or instruction context. Content grades use eight criteria per run. Exposure counts mean that route text appeared in captured context, not that the answer used it. Pooled rounds share the same tasks.
- **Public task challenges:** four question tasks and two planning tasks, each repeated twice per arm. These purposive samples used local grading rules. Pass counts are descriptive and cannot be used as an external benchmark score.

A pass follows each original study's task-specific grading rule, including trusted checks for repairs. Passes across studies are not directly comparable. Text scores and routing content points have different scales and coverage. All subject models in these studies used the same model family at low effort; graders and some source inputs differed. Multiple concurrent execution lanes, provider variability, cached input, and small fixed task sets limit latency and cost conclusions, so this replay omits them.

## Findings supported by the released counts

The four-way pass counts were 6, 6, 6, and 5 of 10. The ablation counts were 4, 6, 4, and 5 of 12. In the ablation, all shared-only sessions read a shared skill; with both sources available, only one of twelve read one. The example diagnostic changed from 0/8 to 4/8 primary passes. Routing content points across two rounds were 87/96, 91/96, and 88/96, while only one of six task rankings repeated exactly. The public question sample passed 6/8 versus 5/8, and planning 4/4 versus 1/4.

These are observations, not causal estimates. The catalog, role, routing, and example effects cannot be isolated from task selection, run variation, prompt exposure, and grading limits. The replay verifies arithmetic and stated denominators only; independent end-to-end reproduction requires the withheld inputs and evaluation environment.

## Other comparisons recovered from the study records

- [Paired counts](paired.csv) summarize 16 tasks with two attempts per arm and reversed order. Both arms retained local instructions. The added catalog exposed 127 compatible skills at the time. The default passed 16/30 and the catalog 15/30 on completed pairs. Two catalog sessions failed to deliver answers. Counting the corresponding baseline successes, delivery was 18/32 and 15/32. Keep these denominators separate.
- A two-task README navigation pilot used ABBA and BAAB. All eight answers hit all five criteria. This ceiling left no room to demonstrate a quality improvement.
- In a six-task follow-up, both a README task map alone and the same map with an AGENTS.md pointer earned 46/48 points. The route appeared in 3/6 and 6/6 sessions respectively. The pointer won one comparison, tied four and lost one. Aggregate arrays record points earned, points possible, observed routes and runs.

These studies overlap in tasks and use different catalog revisions. Do not pool them or extrapolate to every skill in this release.
