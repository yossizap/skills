# Local hard-navigation pilot

Nine single-attempt Qwen3.5-9B Q4_K_M trials used the original `bubbles`, `board`, and `carrier` tasks and their full role and skill instructions. Each task ran with typed read-only `rg`, typed Zoekt search, and typed Zoekt search plus an optional `verify(name)` action. Arm order rotated by task. The local llama.cpp server used thinking enabled, a 512-token thinking budget, 4096 total response tokens per decision, and at most ten decisions including a forced final. The source snapshots and indexes were checked before running. The measured harness was saved at commit `d307913`; the row-level hashes in the [public replay](hard-local-results.jsonl) identify the exact prompt, guidance, role, skill, source revision, and four scripts. The skill texts used for all nine trials preceded later guidance changes.

| Task | Arm | Complete rubric groups | Model calls | Successful index queries | Source reads | Verifier calls | Matched citations | Input / output tokens | Seconds |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| bubbles | rg | 0/5 | 10 | 0 | 0 | 0 | 4 | 44,422 / 2,530 | 67.8 |
| bubbles | Zoekt | 0/5 | 10 | 7 | 0 | 0 | 3 | 60,367 / 2,868 | 95.9 |
| bubbles | Zoekt + verify | 0/5 | 10 | 7 | 0 | 0 | 0 | 37,327 / 2,427 | 67.2 |
| board | rg | 0/5 | 10 | 0 | 2 | 0 | 0 | 38,674 / 2,410 | 73.9 |
| board | Zoekt | 0/5 | 10 | 6 | 2 | 0 | 0 | 37,503 / 2,478 | 62.6 |
| board | Zoekt + verify | 0/5 | 10 | 6 | 3 | 0 | 6 | 32,594 / 2,470 | 70.3 |
| carrier | rg | 0/5 | 10 | 0 | 2 | 0 | 3 | 42,252 / 2,564 | 134.6 |
| carrier | Zoekt | 0/5 | 10 | 7 | 0 | 0 | 2 | 35,390 / 2,558 | 71.1 |
| carrier | Zoekt + verify | 0/5 | 10 | 4 | 4 | 0 | 1 | 81,121 / 3,782 | 132.2 |

All nine cells returned a final answer with thinking mode observed and no truncation or infrastructure stop. A matched citation means the cited location appeared in a tool result; it does **not** mean that the answer's claim was supported. Manual review against the existing task rubrics found zero fully satisfied groups in every cell. Partial facts remain in the answers for review. In the bubbles trials, the model treated task parameters as source filters, issued broad searches that exceeded the six-term bound, and repeated searches instead of opening the FIFO owners. In the board trials it reached configuration files but did not establish the runtime owner chain. In the carrier trials it either stopped for insufficient evidence or inferred a VBUS mechanism without tracing the build selection and source relation. The optional verifier was never selected in any of its three arms, so these data measure verifier **availability**, not the effect of verifier observations.

Input tokens totalled 409,650 and output tokens 24,087 across 775.7 seconds. These are descriptive costs for one local model and three tasks. The observed failures do not establish that indexed search or the verifier cannot help other models or prompted workflows.

## Replay

`hard_local.py --replay` checks cell identity, duplicates, and citation membership without inference. `--require-complete` additionally requires all nine task/arm pairs. Raw tool exchanges remain private. The public JSONL retains final answers and observed citation locations, but no private absolute source paths, model reasoning, or raw tool output.

```sh
python3.11 evaluations/navigation/hard_local.py \
  --out evaluations/navigation/hard-local-results.jsonl --replay --require-complete
```

To run a new local matrix, create a private manifest under `.local/` with one entry per task. Each entry needs `source`, `index`, `fixtures`, `revision`, `snapshot_commit`, and `index_name`; point `source` to a clean Git snapshot and `index` to its verified Zoekt shard directory. `fixtures` is the root used by the optional local checker. For example:

```json
{
  "bubbles": {
    "source": ".local/navigation/bubbles-source",
    "index": ".local/code-search-tools/indexes/zoekt/bubbles_index",
    "fixtures": ".local/navigation/fixtures",
    "revision": "<pinned public upstream revision>",
    "snapshot_commit": "<clean local Git HEAD>",
    "index_name": "bubbles_index"
  }
}
```

Add analogous `board` and `carrier` entries, then run `python3.11 evaluations/navigation/hard_local.py --manifest .local/navigation/manifest.json --zoekt .local/code-search-tools/bin/zoekt --out .local/navigation/hard-cells`. Keep source exports and the private manifest outside Git. The runner resumes saved compatible cells and records the exact measured scripts under the output directory.

Use `stage.sh` to populate the fixture root. Make clean Git snapshots of its `uhd`, `u-boot` and `carrier` subtrees respectively, preserving ignored fixture files such as `build/conf/local.conf`. Create each index with [the local wrapper](../../docs/code-search-tools.md) against the corresponding snapshot. The revision field labels the upstream export. The snapshot commit is the local Git object checked by the runner. Keep the fixture files identical to the material indexed. For the original prompts use the skills at `d307913`. After the pilot the runner added a check that the selected index metadata matches the source and extended preflight timeouts because the first cold carrier status check exceeded 20 seconds before inference.

## Separate follow-up

One [UHD diagnostic](hard-routed.jsonl) at `37cd772` changed the simulation skill to recommend running an available check early and distinguishing testbench overrides from production parameters. With the same optional tool and question, Qwen again spent all nine tool decisions on searches. It made no source read or simulation request and scored 0/5 in 66.5 seconds (41,277 input and 2,452 output tokens). Its claim that no AXI FIFO wrapper existed conflicts with `fpga/usrp3/lib/fifo/axi_fifo.v`. This targeted retry used the earlier failure to choose the change. It is excluded from the matrix.

For a repository owner, give an existing check a descriptive name and state its inputs and observable results. This pilot exposed only a generic `verify(name)` interface. Whether naming a specific simulation would improve selection remains untested. The U-Boot and Yocto tools only follow selected source relationships. They cannot evaluate a full Kconfig or BitBake build. No trial measured SCIP or CodeGraph.

Replay the single follow-up with `--out evaluations/navigation/hard-routed.jsonl --replay` without the full-matrix flag. To repeat only that trial with its original prompts and tools, use a checkout at `37cd772` and the same private manifest.

```sh
PYTHONPATH=evaluations/navigation python3.11 -c 'import hard_local as h; h.ORDER={"bubbles":("verify",)}; h.main()' \
  --manifest .local/navigation/manifest.json --zoekt .local/code-search-tools/bin/zoekt \
  --out .local/navigation/routed
```
