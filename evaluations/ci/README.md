# GitHub Actions checks

The workflows run on standard Ubuntu 24.04 runners. Pushes and pull requests
run deterministic checks. Tag pushes also qualify the installer. Only manual provider
workflows can use metered inference.

| Workflow | Input | Evidence |
|---|---|---|
| [Validate](../../.github/workflows/validate.yml) | Push or pull request | Python 3.8 and 3.12 tests, routing fixtures, profile regeneration, packaged links, all-host installs, targeted private-path and credential checks, advisory Vale and offline replay |
| [Release qualification](../../.github/workflows/release.yml) | Manual branch or version tag | Public installer, checkout identity, offline consumers and comparison with the previous version |
| [Live decision probes](../../.github/workflows/live.yml) | Manual | Scored choices, answer position, time and local token usage |
| [CPU repository trial](../../.github/workflows/repository.yml) | Manual | Two fresh agents modify copies of a Python project. An independent CLI check grades each result. |

## Qualify a release

Dispatch the release workflow on main. Keep the branch still while it runs.
The job fetches the bootstrap script by commit, compares the bytes with the
checkout and installs from the public branch or tag. It fails if the clone
resolves to a different commit. The tag run repeats the check using the tag.
Use the same passing commit for the release.

```sh
gh workflow run release.yml --ref main
gh run list --workflow release.yml
gh run download RUN_ID --name release-qualification
```

The image build needs network access to stage tools. The six restored projects
run with Docker networking disabled. The checks cover CLI contracts, Python
wheel installation and a relocated CMake consumer. The summary distinguishes
fresh execution from archived predictions and measurements. Identical archived
scores across releases provide no new evidence of model quality. Byte counts
measure input size before model-specific tokenization. A missing measurement
appears as a dash. The path checks catch selected patterns and require a
separate publication review for context-specific information.

## Free live checks

For a public repository using standard runners, these commands require no
provider token. Each job fetches a checksum-pinned llama.cpp build and
[Qwen2.5 3B Instruct Q4_K_M](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF).
Inference runs on the runner CPU. The jobs upload score records for seven days.
The model and executable stay on the disposable runner.

```sh
gh workflow run live.yml --ref main -f engine=cpu -f condition=all -f repetitions=2 -f budget=40
gh workflow run repository.yml --ref main
```

Pick one of routing, writing, architecture, maintenance and handoff, or all five.
Smoke selects one question per suite, standard two and extended three. Choose
baseline, skills, personality, combined, pair (baseline and skills) or all.
The call count equals suites × questions × conditions × repetitions. The runner
rejects an undersized budget before inference. Every second repetition swaps
the choices and the answer key. Compare both orders because a model that
always picks A can score half the available points. Invalid replies count as
misses. These decisions measure forced exposure to instructions.

The separate repository trial uses a builder with and without the contract
skill. Each agent has four turns of up to 1,024 generated tokens. Only the
project and scratch directories persist between offline shell commands.
The original project must pass its existing contract and fail the new behavior
before the agents start. The grader checks the enabled flag and validation
through the CLI. It does not score the quality of documentation or tests.
A green workflow means execution and scoring completed. Read the acceptance
fields to see whether the change worked.

## Optional provider use

The decision workflow also supports Codex and Copilot CLI on main. Configure
only the selected provider's repository secret (`CODEX_API_KEY` or
`COPILOT_GITHUB_TOKEN`) and explicitly enable `allow_metered` for that run.
These paths use provider credits. The budget counts prompt invocations, not
tokens, internal requests or currency. Configure provider spending limits
separately. Avoid comparing provider timings or model defaults across dates.

## Saved CPU smoke test

[Run 50323396176](https://github.com/yossizap/skills/actions/runs/50323396176)
tested revision `dbf21bf`. Each condition saw five questions in both orders.
The baseline and personality scored 9/10 each. Skills and combined scored
10/10 each. These are repeated decisions on a small sample. They cannot
establish a general performance gain. Run `python3 evaluations/ci/score.py`
to check the saved answers and token totals without model access.

## Qwen3.5 comparisons

[CPU comparison](../../.github/workflows/compare.yml) runs on main pushes
that change plugins, profiles, the decision runner or CPU harness. It covers
15 A/B decisions in both orders for all four conditions and a fixed repository
repair with a builder in both arms. Every push still runs deterministic checks.

[CPU engineering trials](../../.github/workflows/engineering.yml) runs on
version tags or dispatch. Both workflows use checksum-pinned Qwen3.5 4B and
9B Q4_K_M on separate CPU runners. No provider secrets are required.
A full engineering run uses 24 jobs for inference. Use the report job to
compare the same cases across conditions. Download the artifacts within
14 days to retain the raw records.

```sh
gh workflow run engineering.yml --ref main -f scope=all
gh run list --workflow engineering.yml
gh run download RUN_ID -D measurements
python3 evaluations/ci/compare_results.py measurements all
```

This custom harness calls a llama.cpp chat endpoint on `127.0.0.1:18475`, with temperature 0, thinking disabled and a 32,768-token server context. It injects the selected full `SKILL.md` and/or maintained role text directly as a system message. It tests forced exposure to guidance under this harness, not native Codex, OpenCode, OMP or Claude profile selection and skill discovery. Docker executes the project shell trials and implementation graders; other scored choices run without Docker.

The committed [CPU engineering reference](performance.md) is a sanitized snapshot of the complete baseline, and the [personality review](personality-review.md) traces paired role-guidance wins and losses. The custom [harness](suite.py) and [handoff runner](handoffs.py) provide the prompts and independent grading; `compare_results.py` rejects incomplete or mismatched case sets. The reference combines [projects run 50326040639](https://github.com/yossizap/skills/actions/runs/50326040639) at `35c19bb`, [problems run 50326446625](https://github.com/yossizap/skills/actions/runs/50326446625) at `541ef36`, and the missing 9B CLI skills arm from [retry 50345949893](https://github.com/yossizap/skills/actions/runs/50345949893) at `94fd193c`. The retry merged that arm with its source shard. Because the source revisions differ, use this snapshot as a reference for these recorded cases, not a same-revision estimate across the projects and problems scopes.

To replay the committed reference without inference, dispatch `gh workflow run engineering.yml --ref main -f report_only=true`, or run locally:

```sh
python3 evaluations/ci/performance.py --replay evaluations/ci/baseline.json --out report
```

To regenerate a report from complete local shards without inference, use `bash evaluations/ci/run_local.sh --report-only measurements all` with the same scope and source tree used for collection.

For new measurements, dispatch `engineering.yml` with the intended scope, download its shard artifacts into `measurements`, and run `python3 evaluations/ci/performance.py measurements all --out report` (replace `all` with the dispatched scope). The script writes `report/report.md` and `report/current.json`; the workflow uploads these as `engineering-report`. Raw shards are retained for 14 days; the report artifact for 90 days. The current report compares every matching case and arm against the committed snapshot. It requires the same benchmark version, model identities and case set; keep unrelated runs in separate directories. Use `--baseline PATH` to compare against a compatible alternate snapshot. Promote a new committed baseline only after reviewing full paired outcomes, costs, failures, source identity and changed cases; a completed run does not promote itself.

For local collection, use Python 3.9+ and run `bash evaluations/ci/run_local.sh measurements all` from the checkout root, replacing `all` with `projects` or `problems` if needed. The script selects an available `python3.9` through `python3.12` when default `python3` is too old; set `PYTHON=/path/to/python3` to choose another interpreter explicitly. It fetches checksum-pinned llama.cpp and GGUF files, builds the grading image when needed, runs both models and all four arms, and writes a report under `measurements/report`. Complete shards are skipped on a rerun; incomplete shards are retained as partial files before replacement. The output records source identity and refuses to mix results from a different revision or working tree. This path needs network access for the pinned assets and staged public sources, Docker for project shell and code grading, and enough CPU time for the full workload.

If one engineering job times out, inspect its uploaded `results.jsonl` for
missing arms. Retry one incomplete arm from the same source run:

```sh
gh workflow run engineering-retry.yml --ref main -f source_run=RUN_ID -f model=9b -f task=cli -f arm=skills
```

The retry runs only that arm on a CPU runner, replaces any partial rows for it,
and uploads `merged/results.jsonl` with the original completed arms. The merge
fails if the selected arm was already complete, any other arm is missing, or
the rows have duplicate or inconsistent case coverage. Put the merged file at
`measurements/MODEL-TASK/results.jsonl` when assembling a full report from the
other jobs' artifacts.

Use the same scope for dispatch and reporting. Use `projects` for the four
handoffs, `problems` for the other tasks. Use separate folders for unrelated
runs. The report rejects missing arms, duplicate observations and mismatched
case sets. A passing workflow indicates completed measurement. Model failures
count against the corresponding condition.

| Cases per model and arm | What the grader checks |
|---|---|
| 30 routing | Exact first skill or NONE on the first 30 challenge prompts. All arms see the same candidate names. Skills add descriptions. |
| 10 navigation | Find a file and function in a Python signature index. This measures lookup within a supplied index. |
| 8 architecture | Exact integer capacity and scheduling calculations. |
| 8 debugging | Six source excerpts with six claims each plus two language controls. Every claim must match. |
| 8 writing | Correct selected typos and preserve all other wording exactly. |
| 12 implementation | Nine UHD-related exercises and three arithmetic controls. Python submissions run in an offline container against hidden vectors. |
| 4 creation + 4 maintenance | Queue validation, CMake library, Python wheel and interval CLI. An independent checker tests behavior after each stage. |

Each case rotates baseline, skill, personality and combined guidance.
The runner supplies the designated full SKILL.md directly except in routing.
It measures forced exposure. Each creator has five turns, each capped at
1,536 generated tokens. A fresh consumer gets the same allowance and the
resulting tree, including any project guidance. It inherits no conversation
or scratch directory. It can repair a failed creation. Maintenance scores
therefore include the effect of the starting tree. The grader checks behavior
and leaves README quality, implementation style and test quality ungraded.

Use the per-task wins and losses first. The totals weight routing heavily.
Calls include retries, token totals include repeated context, and summed
trial seconds include agent shell commands. Hosted CPU speed varies.
Use the same revision, model, environment and case set when comparing changes.
The Linux image and package indexes can drift. Repeat close results before
using them to change a skill. The automatic release checks remain separate.

The handoff table separates maintenance on a passing project from attempts
to recover a failed creation. An empty initial file listing and a truncated
first action are separate diagnostics. A creator can run out of output
tokens before the harness executes its first script.

## Changed engineering skills

The optional `engineering` suite adds three decisions for each of 14 skills without changing the archived five-suite smoke denominator. With a local llama.cpp server listening on loopback port 18475, use a fresh path:

```sh
python3 evaluations/ci/live.py --suite engineering --engine cpu --scope extended --condition pair --repetitions 2 --budget 168 --output engineering.jsonl
python3 evaluations/ci/regrade_engineering.py engineering.jsonl
```

Each skill has a direct question, a failure case and a boundary case. The second repetition reverses the options. Replay rejects missing or duplicated decisions and disagreements with the maintained keys. Correct in both orders is a stricter metric than raw accuracy. These decisions measure recognition under forced exposure. Use the installed-package, restart, artifact and browser checks to test execution. This optional suite is separate from the frozen engineering-v1 matrix.

### Compare saved models

Run `python3 evaluations/ci/decision_report.py luna.jsonl qwen.jsonl --out comparison` with one named model per file. Add `--partial` to show incomplete coverage or `--plot` for a standalone Plotly HTML figure. The standard-library path writes deterministic `report.md` and `report.json` in a new directory, with input and fixture hashes in JSON. Levels 0, 1 and 2 are the fixture's direct, failure and boundary questions, not calibrated difficulty estimates. Retain historical output directories and compare the same matched cases under the same fixture and scoring rules. Missing usage is unavailable. For the frozen CPU workload use `performance.py` and its versioned baseline; do not merge its timings with this decision suite.
