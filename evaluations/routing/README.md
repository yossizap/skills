# First-skill selection

The fixture holds 160 independent requests across eight areas. Each area has 18 positive cases and two trivial controls. The two TSV files contain area, acceptable first skill names separated by `|`, and request. Only request text is passed to Codex. File letter and one-based row give a stable ID. Keep rows in order. Use new fixtures when testing improvements informed by these results.

## Reproduce

Use a baseline Codex home with this checkout's full skill set installed and no global routing block. Keep the same provider, tools, host instructions and skill visibility across conditions. Avoid running from a parent directory with additional instruction files. The runner rejects this collection's routing block in global instructions. A new output directory is required. Omitting `--out` performs only offline checks.

```sh
python3 evaluations/routing/run.py
python3 evaluations/routing/run.py --model gpt-5.6-sol --seed 173 --out .local/evaluations/selection-01
python3 evaluations/routing/report.py .local/evaluations/selection-01/scores.tsv
```

The default `--guidance current` uses `profiles/shared/routing.md`. To repeat the published conditions, use `--guidance first` for the first main trial, `--guidance revision` for the second main trial, and `--challenge --guidance revision` for the challenge. These choices read the exact archived text in `results/first.md` and `results/revision.md`; `run.json` records the selected source and text. Each live run needs its own new output directory. Live model results may vary; the report commands below reproduce the recorded scores without model calls.

The live command starts 20 billable read-only Codex sessions with low reasoning. Ten fixed shuffled groups of 16 run in fresh temporary Git directories. A has no project instructions. B receives the shared routing text in a project AGENTS.md. This tests the guidance in an instruction file before global installation. The same requests run in the same order within each pair, with alternating AB and BA pairs and two concurrent lanes. Tool calls and malformed answers invalidate a batch. Check that the paired input counts differ as expected. Preserve failed attempts when repeating a run.

Grade the first named skill only. Ignore bundle qualification and case. Count native Documents, Presentations and Spreadsheets as equivalent to docx, pptx and xlsx. NONE means no skill. Report changes in both directions and false triggers separately. Each case shares a prompt with other requests, so the 160 rows are not independent statistical trials. A selection score cannot demonstrate automatic activation, task correctness, or the cost of loading skill bodies. Raw JSONL, usage, per-call elapsed seconds and the exact guidance stay in the output directory. Publish only reviewed fixture and result data.

## Independent challenge and archived predictions

A separate author supplied 48 more cases after the first trial. One control (challenge18) duplicated a59 exactly. Preserve the original batches for reproducibility and automatically exclude that repeat from challenge scores. The suite has 207 distinct requests. Repeating published cases is regression testing. Reserve fresh unseen prompts for new claims.

```sh
python3 evaluations/routing/run.py --challenge --guidance revision --out .local/evaluations/challenge-01
python3 evaluations/routing/report.py evaluations/routing/results/first.tsv
python3 evaluations/routing/report.py evaluations/routing/results/revision.tsv
python3 evaluations/routing/report.py evaluations/routing/results/challenge.tsv --challenge
```

The challenge uses three pairs of 16, six live calls. Each report command reads existing data offline. [Results and limitations](results/README.md) describe the recorded runs.

## Regrade a catalog change

Use the full standard and independent challenge fixture, excluding the recorded duplicate, plus `engineering-changes.tsv` for changed skills and near misses. Compare an explicit baseline commit with the current working tree; this tests the visible descriptions and shared routing under a common prompt, not host discovery or downstream work. Use a fresh output directory and an isolated OpenCode configuration without installed guidance or enabled tools for attribution-grade runs. Local endpoint mode injects only the captured catalog and prompt.

```sh
python3 evaluations/routing/catalog_pair.py /tmp/route-qwen --base HEAD --model qwen9 --endpoint http://127.0.0.1:18473/v1
python3 evaluations/routing/catalog_pair.py /tmp/route-luna --base HEAD --model 'openai/gpt-6-luna#low'
python3 evaluations/routing/catalog_pair.py /tmp/route-qwen --replay
```

The replay uses the saved plan and responses without a model. Inspect `scores.tsv`: `MISSING`, `INVALID`, `FAILED` and `BLOCKED` never count as correct answers. Live generation may vary despite matching prompts and order. The browser integration regression is opt-in with `SKILLS_TEST_BROWSER=1`; it requires Plotly, Node, Playwright and Chrome.
