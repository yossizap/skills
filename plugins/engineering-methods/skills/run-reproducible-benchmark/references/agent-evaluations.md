# Reproducible agent evaluations

Define the task, input checkout or artifact, allowed tools, model and effort, time and token limits, and observable success rule before any run. Hold those fixed across conditions. Keep local guidance and shared catalog exposure as two separate axes when asking whether either helps. A 2×2 design uses A neither, B shared only, C local only, D both. For a layout comparison, change only the layout assignment and preserve skill content and retrieval access. Record any unavoidable difference as a confound.

Include prompts that naturally call for the skill without naming it, prompts
that explicitly invoke it, and nearby tasks where it should stay inactive.
Keep these trigger types separate in the results; an explicit invocation alone
does not show that ordinary task routing works.

## Schedule

Use matched tasks in every condition. Generate the order before launches and retain its CSV with the trial manifest:

```sh
python3 scripts/agent_schedule.py --design pair --blocks 2 task-one task-two > schedule.csv
python3 scripts/agent_schedule.py --design williams --blocks 4 task-one task-two > schedule.csv
python3 scripts/agent_schedule.py --design three-condition --blocks 6 task-one task-two > schedule.csv
python3 scripts/agent_schedule.py --design randomized-block --seed 42 --blocks 5 task-one task-two > schedule.csv
```

Paths above are relative to this skill directory. `pair` alternates ABBA and BAAB by task and block. `williams` rotates four balanced rows; across four blocks each condition occupies each position once and each ordered adjacent pair occurs once within rows. `three-condition` cycles all six A/B/C permutations; across six blocks each condition occupies each position twice and each ordered adjacent pair occurs twice. For example, compare A current guidance, B a task map near the top of README, and C the same map near the top of `AGENTS.md`. If C requires creating an `AGENTS.md` absent from A and B, record the new file and its host injection behavior as a confound. A seeded randomized complete block gives each of A, B, C and D one slot per task block. Five independent blocks can be a useful example floor for a consequential comparison, not a universal threshold; choose the count from variability and decision cost. The same seed and task IDs reproduce the order. These orders reduce position and carryover imbalance, but cannot remove learning, shared state, drifting services, or host-load effects. Use fresh sessions and isolated writable copies. Check that a local skill is actually registered and accessible, and that the shared catalog is exposed only in the intended conditions. Verify the actual context injected by each host, not just the repository files. Record what guidance was visible separately from what the agent opened or acted on; visibility alone is not activation. Record effective permissions rather than inferring exposure from file presence.

## Records and scoring

For each task × condition × repetition, retain the scheduled and actual order, exact prompt, source revision and dirty state, input hashes, skill inventory and versions, model and effort, effective instructions, tool permissions, runtime environment, launch and completion times, cached input, uncached input and output token counts, command/tool trace, answer or patch, checker output, and failures. Keep original artifacts immutable. Treat interrupted, invalid, and missing runs as visible outcomes, with the reason and any rerun decision declared before scoring.

Score with a task-specific rubric or independent behavioral check fixed in advance. For repairs, replay the production patch on a clean broken seed and run a held-out check. Distinguish a patch replay or checker infrastructure error from a tested bad fix. For research or planning, require cited evidence, a concrete decision, and an independent check of critical claims. Blind the judge to condition labels when feasible. Report per-task paired results, condition totals and variation, costs, and the exact coverage limit. Avoid treating repeated calls or multiple rubric items from one task as independent tasks.

Score activation, process, and outcome separately: whether the intended skill
was used, whether its required steps and evidence limits were followed, and
whether the task passed the independent check. Record unnecessary edits as a
separate cost or failure, even when the requested change passes.

## Navigation and index costs

Cross skill exposure with query access (neither, skill only, index only, both). Keep ordinary source access equal. Record whether the agent queried the index and checked the cited lines. Include a direct lookup and a multi-hop question with a plausible wrong path. Test stale revisions and alternate configurations separately.

Measure files opened and bytes returned where observable. Label estimates and unknowns. Report cold build time, index size and incremental update cost separately from query time. Compare uncached input, cached input, output, calls and latency at equal correctness. If an index takes B seconds to build and saves S seconds per correct task, B/S tasks recover the initial time only when S is positive. Account for refreshes over the same period.

## Interpretation

Compare B−A for shared catalog, C−A for local skills, and D−B or D−C for the complementary axis. Also inspect the interaction, because an improvement in D need not equal the sum of individual effects. For a layout-only test, hold skill exposure fixed and compare two trees with the pair schedule. Repeat at other exposure levels only if the interaction matters. State failures and negative results. Do not attribute a difference to skills when task inputs, context length, available tools, checker behavior, or runtime resources also changed.
