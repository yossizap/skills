# Earlier public-task evaluation

This is a **descriptive, adapted** evaluation of one model (`gpt-5.6-sol`, low reasoning), with one attempt per case and condition. `cases.csv` contains 22 sanitized per-case records. Run `python3 evaluations/earlier/replay.py` from the repository root to recompute the aggregates. No task inputs, transcripts, candidate patches, session homes, private paths or provider identifiers are published here.

Six cases compare no added skills (`baseline`), selected collection methods (`ours`), and three unchanged Superpowers methods (`superpowers`). Four SkillsBench cases also compare their original task-specific packages (`task-specific`). All methods used the same model and original executable assertions. The method totals cover six cases each; task-specific totals cover four. The two Superpowers Evals cases are small bug-fix controls adapted to a single initial request, without their original conversation actor or independent judge. This is **neither an official Superpowers Evals score nor a SkillsBench paper replication**.

| Method | Cases | Full original passes | Agent seconds | Input tokens | Cached input | Uncached input | Output tokens | Median peak input context |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| baseline | 6 | 3 | 400.4 | 636790 | 584320 | 52470 | 17368 | 16479 |
| ours | 6 | 3 | 469.3 | 897609 | 822272 | 75337 | 19391 | 19598 |
| superpowers | 6 | 3 | 542.9 | 1194894 | 1110656 | 84238 | 23083 | 22685 |
| task-specific | 4 | 3 | 405.2 | 685466 | 631936 | 53530 | 17590 | 23878 |

Original per-case assertion scores are in `cases.csv`. The first three methods each passed both small Superpowers controls and the TF-IDF case. For dialogue, baseline/ours/Superpowers scored 34/35 and the source package 35/35; the failed check excludes a represented terminal `End` node from traversal, so the difference depends on representation convention. For prefix cache, the four scores were 9/10, 5/10, 5/10 and 10/10; the source package specifies a detailed policy variant that the task request does not. For spreadsheet recovery, every method scored 18/19 because the reference averages five annual values where peer cells average six. These are the **original scores**, with validity flags, not adjusted engineering correctness scores. TF-IDF retained its original correctness and speed gates.

## Provenance and limits

- Superpowers source revision: [`22f0b463`](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7). Superpowers Evals fixtures and checks: [`e64684cd`](https://github.com/prime-radiant-inc/superpowers-evals/tree/e64684cd1fa270c464ac797747e45bbe8d127e8b). Its [testing guide](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/docs/testing.md) distinguishes infrastructure tests from behavioral evaluations.
- SkillsBench task source revision: [`c4fd665a`](https://github.com/benchflow-ai/skillsbench/tree/c4fd665ad7221c9071263668fd77adf6ad3703d7/tasks). Its [release write-up](https://www.skillsbench.ai/blogs/skillsbench-1-1) describes a different roster and harness; its aggregate is not a comparator for this sample.
- The [S3FIFO author implementation](https://github.com/1a1a11a/libCacheSim/blob/5fa68ef6902350aa9734398862bec7912d59f5e3/libCacheSim/cache/eviction/S3FIFO.c) uses different threshold and queue-sizing rules from the task's specified variant. The cache score therefore measures conformance to that task's oracle.

The original study had 15 completed cells, two interrupted by host storage exhaustion, and one not started. A later recovery completed only missing cells and extended Superpowers-method coverage uniformly over four SkillsBench cases; `phase` retains this split. No completed result was replaced. A failed setup batch before model calls is excluded. The recovered phase can differ in provider/cache conditions. The original run used two disjoint CPU lanes, sequential conditions within each task and rotating order. One attempt per cell, cache effects, host timing, and the adapted harness prevent significance or broad skill rankings. Input tokens accumulate across requests; cached input is a subset, peak context is a separate measure, and time includes external latency. The source task packages can include executable tools and exact domain conventions. Only aggregate and sanitized case data are released, so this replay verifies arithmetic rather than independently reproducing model execution.

The earlier private pilots used custom and historical fixtures, changed an oracle after an exploratory result, or lacked a public benchmark score. They are excluded from this public benchmark. No upstream task material is copied into this directory.
