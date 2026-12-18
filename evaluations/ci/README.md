# GitHub Actions checks

The workflows run on standard Ubuntu 24.04 runners. Pushes and pull requests
run deterministic checks. Tag pushes also qualify the installer. Only manual
workflows run inference.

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
