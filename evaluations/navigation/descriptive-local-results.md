# Descriptive check action diagnostic

Three single-attempt Qwen3.5-9B Q4_K_M trials repeated the original hard-navigation tasks' **verify arms** in bubbles, board, carrier order. The only intervention was replacing `verify(name="…")` with a case-specific, no-argument typed action: `simulate_fifo`, `trace_board_config`, or `trace_yocto_machine`. Each action used the same underlying `hard_tools.verify` implementation and was described as returning bounded raw observations. The model retained Zoekt search, source reading, the original task, and the full measured role and skill text from commit `d307913`. Historical guide, role, skill, and task prompt hashes were checked against the [nine-cell pilot](hard-local-results.jsonl) before each trial. The new [three-row public record](descriptive-local-results.jsonl) contains answers, hashes, costs, and action metrics without private paths or reasoning text.

| Task | Check action | Prior called? | Named action called? | Complete rubric groups, prior → named | Input tokens, prior → named | Output tokens, prior → named | Seconds, prior → named |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| bubbles | `simulate_fifo` | 0 | 0 | 0/5 → 0/5 | 37,327 → 52,165 | 2,427 → 3,000 | 67.2 → 124.8 |
| board | `trace_board_config` | 0 | 0 | 0/5 → 0/5 | 32,594 → 37,576 | 2,470 → 2,205 | 70.3 → 69.6 |
| carrier | `trace_yocto_machine` | 0 | 0 | 0/5 → 0/5 | 81,121 → 86,938 | 3,782 → 3,806 | 132.2 → 148.7 |

All three returned a final answer in ten decisions with thinking observed and no truncation or infrastructure error. No named check was selected, so the model never received its raw observations. The bubbles and board answers stopped after unsuccessful source discovery. The carrier answer inferred a VBUS cause and DTS edit without tracing the machine-specific build path or the overriding fragment. Manual review found no fully satisfied rubric group in any new cell. The descriptive names did not change checker uptake or complete-task correctness in these three attempts. Input tokens increased by 25,637 total, output tokens by 332, and elapsed time by 73.4 seconds; these single attempts cannot establish a stable cost effect.

The saved JSONL can be inspected without loading private source snapshots. To run new local calls, supply a private manifest with the same `source`, `index`, `fixtures`, `revision`, `snapshot_commit`, and `index_name` fields described in the [hard pilot report](hard-local-results.md). The runner checks clean source snapshots, matching index metadata and freshness, original task/context hashes, and independent checker preflight before inference.

From the repository root, the first command checks citation membership in the saved answers without inference. The second runs three new trials with the local server and requires Git history containing `d307913` and an unused output directory.

```sh
python3.11 evaluations/navigation/hard_local.py \
  --out evaluations/navigation/descriptive-local-results.jsonl --replay
python3.11 evaluations/navigation/descriptive_local.py \
  --manifest .local/navigation/manifest.json \
  --prior evaluations/navigation/hard-local-results.jsonl \
  --zoekt .local/code-search-tools/bin/zoekt --out .local/navigation/descriptive
```
