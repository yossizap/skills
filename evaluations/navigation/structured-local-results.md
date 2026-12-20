# Structured local navigation results

One Qwen3.5-9B Q4_K_M local run covered two original navigation questions
(`ingress`, `thumbnail`) in a 2×2 skill × search-backend design. Four additional
calls adapted the earlier `audio` and `gate` six-claim sets; these prompts are
distinct from the original questions and are reported separately. There was
one retained attempt per cell. Four earlier calls were invalidated by a search
scope interface defect and replaced once, for 16 attempts total.
In the primary design `role` and `current` use rg, while `index` and `both`
use Zoekt; `current` and `both` include the task skill.

The model used a loopback llama.cpp endpoint, temperature 0, thinking enabled
with 512 budget tokens, at most 4096 generated tokens per decision, and at most
eight decisions including final. Search, file listing, source reads, and integer
arithmetic were typed actions with no model shell. Source and index revisions,
role and skill hashes, answers, observed source locations, usage, and time are
in [the compact JSONL](structured-local-results.jsonl). Reasoning text and raw
tool output are absent. Index construction time is excluded from cell time.

| Case | Arm | Status | Strict | Reviewed | Owner read | Structured cite | Index invoked/succeeded/with hits | Model calls | Input/output tokens | Seconds |
| --- | --- | --- | ---: | ---: | :---: | :---: | ---: | ---: | ---: | ---: |
| ingress | role | complete | 0/4 | 3/4 | Y | N | 0/0/0 | 6 | 15990/1956 | 97.9 |
| ingress | index | complete | 0/4 | 4/4 | Y | Y | 3/3/2 | 6 | 16415/1983 | 68.3 |
| ingress | both | complete | 0/4 | 4/4 | Y | N | 2/2/2 | 8 | 27027/2320 | 107.5 |
| ingress | current | complete | 0/4 | 4/4 | Y | N | 0/0/0 | 7 | 23967/2209 | 68.4 |
| thumbnail | current | complete | 3/4 | 3/4 | Y | N | 0/0/0 | 7 | 24620/2322 | 81.2 |
| thumbnail | both | complete | 4/4 | 4/4 | Y | N | 1/1/1 | 7 | 20265/2093 | 59.6 |
| thumbnail | index | decision limit | 0/4 | 0/4 | Y | N | 2/2/1 | 8 | 19753/2679 | 78.6 |
| thumbnail | role | complete | 4/4 | 4/4 | Y | N | 0/0/0 | 4 | 9707/1507 | 44.8 |
| audio | rg | complete | 0/6 | unscorable | N | N | 0/0/0 | 8 | 11354/1556 | 50.3 |
| audio | Zoekt | complete | 0/6 | unscorable | N | N | 6/6/0 | 8 | 11354/1556 | 39.9 |
| gate | Zoekt | decision limit | 0/6 | 0/6 | N | N | 7/7/1 | 8 | 17056/1275 | 51.7 |
| gate | rg | decision limit | 0/6 | 0/6 | N | N | 0/0/0 | 8 | 16932/1297 | 33.8 |

Strict scoring requires the requested JSON array or six binary digits in
`final.answer`. The ingress finals instead used prose. A separate review of
their four labeled values found 4/4 for index, both, and current; role had
3/4 because it called 5 the largest count that *does not* assert nearly full,
contradicting both its numeral and the source predicate. Thumbnail's reviewed
values match strict scores. The two audio finals guessed all zeros while
claiming the populated source tree was empty; without a source read or grounded
answer they receive no reviewed credit. Gate had no final answers. The retained
strict total is 11/56; reviewed primary-task facts are 26/32. The adapted
tasks add no grounded facts.

Index invocation, successful query execution, and nonempty source hits are
separate columns. The first ingress index query used regex alternation in a
literal-search action and returned no hits; later queries found evidence. Both
audio arms repeatedly used regex syntax in literal search and then supplied
`*` to a substring-only file listing action. The model inferred an empty tree
from those failed formulations. Independent offline checks found `private` in
`runs.csv` and `wr_head_addr` in `axi_packet_gate.v` under both backends when
each was queried as a single literal. Gate reached its decision limit in both
arms.
Only ingress/index provided a structured citation list that matched observed
source lines; other completed answers sometimes mentioned lines in prose.

The four discarded infrastructure-invalid calls are retained privately. The
original thumbnail/current and thumbnail/both calls searched with scope `.`;
the original ingress/both and ingress/current calls used a valid directory
scope. The harness erroneously required a file for search scope and returned
"Unavailable text file". Ingress/current also tried `uhd`, which is not a
valid path relative to the already selected UHD root; that separate model
error was not changed. The repair accepts `.` and directories in both
backends. The four affected cells were rerun once; no other cells were rerun.

This is a small, single-attempt pilot. Format failures, search formulation,
decision limits, and replacement order limit causal claims about the skill or
index. Replay the compact score records with:

```sh
python3.11 evaluations/navigation/structured_local.py \
  --out evaluations/navigation/structured-local-results.jsonl --replay
```
