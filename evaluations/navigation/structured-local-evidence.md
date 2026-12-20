# Measured evidence navigation pilot

Four fresh local Qwen3.5-9B Q4_K_M trials repeated the adapted `audio` and
`gate` questions with independently measured observations injected **before**
the question. The observation helper returned values and edge traces under
stable IDs, without answer bits. The same text was reused across the two
search arms for each case. The neutral follow-up guide, role, skill, source,
arm order, 8-decision limit, 4096 response-token cap, and 512 thinking-token
budget were fixed. [Compact outputs](structured-local-evidence.jsonl) include
the exact answers, source and guidance hashes, observed source locations,
usage, and status; they omit reasoning and raw tool output.

| Case | Search backend | Typed facts | Evidence ID in `citations` | Model calls | Search calls | Input/output tokens | Seconds |
| --- | --- | ---: | :---: | ---: | ---: | ---: | ---: |
| audio | rg | 4/6 | N | 1 | 0 | 1700/757 | 17.0 |
| audio | Zoekt | 4/6 | N | 1 | 0 | 1700/757 | 12.5 |
| gate | Zoekt | 6/6 | N | 3 | 0 | 6678/1231 | 24.1 |
| gate | rg | 6/6 | N | 3 | 0 | 6678/1231 | 30.1 |

The audio answers were identical: `[0,1,1,0,1,0]` against
`[0,1,0,1,1,0]`. Both correctly used A4 to reject private's 20001 µs
completion, A5 for compact's 40000 µs deadline, A6 for the misleading
private PASS, and A2 for shared's 12 errors. Both incorrectly treated A3's
`parity_run=reference` as vector parity evidence. Both explanations stated
that A1 gives 100 µs worst slack but placed `0` in that fact position. The
`citations` arrays used source-style locations with incorrect CSV line numbers
instead of the A IDs named in their explanations. Manual review accepted the
four correct facts per arm and rejected the other two.

Both gate answers gave `[1,0,1,1,0,0]` and correctly reconciled every bit
with E2, E3, E6, or E7 accepted-edge values. The E3 observation includes
`enqueue=1`, `enqueue_addr=2`, and post-edge head 3; E6 includes the error
rewind to address/head 3 with no enqueue; E7 ends at address/head 4. Manual
review accepted all six facts per arm. Their structured `citations` arrays
were empty, and both falsely said the source file was absent after trying a
root-relative path that omitted its directory and a filename wildcard the
measured harness did not yet support. Their correct gate trace comes from the
injected observations, not a successful source read.

No evidence cell searched either backend, so this run cannot compare rg with
Zoekt. It shows that direct measured values can support the gate facts while
the audio parity and slack interpretations still failed. Each arm has one
attempt. The independent gate testbench observes seven accepted edges at
WIDTH=8, SIZE=4 with no input bubbles or sink backpressure; it does not
validate other gate configurations or timing.

The measured evidence hashes are `bfffbe3b13cc9e3d02192567188cff8a5d5be91f9473852f0fb6b702b9003cbf`
for audio (A1–A6) and `f236ee8a7044277545e8012d9d06a6968fb16fc9bac378c29b293681fdb85295`
for gate (E1–E7). The injected guide hash is
`1a28883954f40c4c91d5792dca0d53e062ba288d50b407814d0d19fda721a056`;
exact prompt hashes for each pair are in the JSONL. The observation helper
now takes the staged fixture root as an explicit argument, checks pinned
input hashes and the public UHD revision listed in `stage.sh`, and reproduces
the exact measured trace hashes. The earlier public pilots still replay.

After these trials, the reusable harness added case-insensitive basename glob
matching for filename listing (`*axi*`) and stopped exposing absolute source
paths in failed read errors. These changes were **not** used in the four
measured trials. No further inference was run.

```sh
python3.11 evaluations/navigation/structured_local.py \
  --out evaluations/navigation/structured-local-evidence.jsonl --replay
```

The [earlier follow-up](structured-local-followup.md) also scored 20/24.
Across all four trials, reported input plus output tokens fell from 101,256
to 20,732 and model calls from 32 to 8. These totals include repeated input
and exclude the work of preparing traces. The guide examples, read pagination
and search feedback also changed between runs. This comparison measures
reasoning with supplied observations and cannot isolate the effect of traces
or predict the cost of autonomous discovery.
