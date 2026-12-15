# Technical editing trials

Run `python3 evaluations/prose/run.py` with a local Vale binary to count suggestions without calling a model. The first 40 synthetic cases informed rule development. The last 20 came from a separate author without access to the rules. Two protected fields in the latter were corrected before running so the original faulty spelling could change. Columns are kind, edit/keep, protected literal substrings separated by pipes (or a dash for none), and input. Keep row order stable.

## Compare editing with and without suggestions

```sh
python3 evaluations/prose/run.py --out .local/prose-run
python3 evaluations/prose/score.py .local/prose-run --prepare
# Review .local/prose-run/review.tsv and fill both pass columns
python3 evaluations/prose/score.py .local/prose-run
```

The first command makes twelve billable GPT-5.6 Sol low calls, six matched sets of ten, alternating AB and BA across two lanes. The prompt, input order, host and model are shared. B adds only Vale messages for flagged passages. No tools or expected answers are provided to the editor. Each set mixes genres. An unflagged item in B can still be affected by suggestions on other items.

The review sheet mixes left and right per item. Before checking which arm produced each answer, assign 1 for publishable and 0 for needs work. For an edit, require removal of the main defect, a readable sentence or commit subject and preservation of facts, qualifications, identifiers and intent. Reject invented details or dropped constraints. For controls, require the original unchanged. A malformed source with missing information should keep the uncertainty visible. Explain failures in the note column. Literal retention is a separate diagnostic, since legitimate rephrasing can change a literal. Do not grade by whether Vale stops warning.

The reviewer can infer the arm from the wording. Use another reviewer for consequential decisions. The trials assess short passages, not full document editing or tool activation. Model calls require provider access. The linter and archived scoring do not.

## Recorded comparison

Run `python3 evaluations/prose/score.py evaluations/prose/results` to reproduce the score from the [blinded judgments](results/review.tsv) and saved responses. A is plain editing. B adds the [recorded suggestions](results/alerts.json). Both used Codex CLI 0.177.4 and GPT-5.6 Sol low. Vale 3.13.0 ran locally before the model calls.

| Outcome | A | B |
|---|---:|---:|
| Edited passages accepted | 30/36 | 33/36 |
| Clean controls unchanged | 24/24 | 24/24 |
| Development set | 35/40 | 38/40 |
| Independent set | 19/20 | 19/20 |
| Total | 54/60 | 57/60 |
| Input tokens including cache | 105878 | 106491 |
| Cached input tokens | 88576 | 88576 |
| Output tokens | 1028 | 745 |
| Summed model call seconds | 57.26 | 50.27 |

The linter flagged 20/24 development edits and 6/12 independent edits with no warnings on 24 controls. B improved four decisions and regressed on one. Two of the differing cases (4 and 7) had no direct suggestions. Cases 8, 12 and 24 improved with a direct suggestion. Both arms normalized sha256 to SHA-256. B also spelled out the phase count in case 34. These literal differences preserved meaning in context.

The single reviewer scored shuffled pairs before revealing the arm. The reviewer knew the rules and some cases helped shape them. One short run per arm with shared batch context cannot isolate a per-suggestion effect. The independent subset showed no gain. Keep the checks advisory. Seconds exclude linting and combine concurrent calls. They do not establish a speed advantage.
