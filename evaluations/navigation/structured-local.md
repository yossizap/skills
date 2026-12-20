# Local structured navigation pilot

`structured_local.py` runs twelve one-shot Qwen3.5-9B trials against pinned,
read-only public source: four arms each for `ingress` and `thumbnail`, then
two search-backend arms each for the adapted `audio` and `gate` claim sets.
The first eight cells cross task skill text with rg or Zoekt search. The last
four hold the task role and skill fixed while changing only the search backend.
The two adapted claim prompts are distinct from the original tasks and their
scores must be reported separately.

Stage the source revisions specified in `stage.sh`. Make clean, content-identical
Git snapshots of the two public source exports for Zoekt indexing, and create
fresh indexes named `uhd_public`, `imagemagick_public`, and `audio`. Supply a local
llama.cpp OpenAI chat endpoint at `127.0.0.1:18475`. Confirm each index
matches its source and that the model reports healthy before running. The
runner makes no changes to the source trees and writes private decisions and
answers only under the chosen output directory.

```sh
python3.11 evaluations/navigation/structured_local.py \
  --source .local/public-source \
  --index .local/zoekt-indexes \
  --zoekt .local/zoekt-bin/zoekt \
  --out .local/structured-navigation
python3.11 evaluations/navigation/structured_local.py \
  --out .local/structured-navigation --replay
python3.11 evaluations/navigation/structured_local.py \
  --out .local/structured-navigation \
  --export evaluations/navigation/structured-local-results.jsonl
python3.11 evaluations/navigation/structured_local.py \
  --out evaluations/navigation/structured-local-results.jsonl --replay
```

Each model decision is JSON constrained by the llama.cpp schema and can only
list filenames, search literal text, read a bounded line window, calculate
integer arithmetic, or finish. rg and Zoekt return the same `path:line: text`
format and complete source lines within the same roughly 4 KB result budget.
The index arms use Zoekt for every search; the other arms use rg. The model
has eight decisions including final, with 4096 response tokens and a 512-token
thinking budget per decision. A recorded truncation or decision limit remains
an outcome; the runner does not retry it. Thinking-mode mismatch and tool
infrastructure failures stop the remaining schedule.

Replay checks the stored per-fact score against final answers and source lines
actually shown in tool outputs, then prints completion, owner-read, citation,
query, token, and time metrics. The compact export retains answers and observed
line locations but omits raw tool output, reasoning, and private source paths.
It never contacts the model. These twelve
single attempts are descriptive evidence, not a causal estimate of skill or
index effects.

For the separate [audio/gate follow-up](structured-local-followup.md), pass
`--followup` to the inference command and choose a new output directory. The
follow-up adds explicit literal, regex, and OR-term search modes, a typed final
fact array, zero-hit recovery hints, and bounded read pagination. Its scored
guide used task-overlapping examples; the current default uses neutral
examples. Keep the two result sets separate.

For [measured evidence trials](structured-local-evidence.md), add `--evidence`
to `--followup` and use another new output directory. The runner calls the
fixture-pinned `measure_claims.py` helper once per case, injects its unchanged
ID-tagged trace before the question, and records trace, guide, and prompt
hashes. The public export and replay commands are the same as above with that
new directory and a distinct JSONL target.
