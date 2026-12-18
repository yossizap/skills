# Builder transfer and lead review

These are two small, matched follow-ups to the [maintenance pilot](maintenance.md). They compare the profiles at `c443aa6` and `6137e53` on a local Qwen3.5-9B Q4_K_M server. They measure behavior on fixed cases, not a general improvement across models or repositories.

## Builder transfer

`transfer.py` gives each arm the same restored `-role/create` seed, task, `evolve-software-contracts` skill text, and shared rule. Only the builder profile changes. The old and revised arms each attempt the prior CLI `--exclude` case and four fresh maintenance tasks: queue multiplier, CLI prefix filtering, library checked addition, and library decimal parsing. Their order alternates by task. Each trial uses thinking mode, up to six tool turns, and a 4,096-token generation limit per turn. The local server supplies a 512-token reasoning budget through `local_shell.generate`.

The runner checks the unchanged seed first, copies it for each arm, and grades the final tree with an independent old-behavior and new-behavior check in offline Docker. It also runs the candidate's maintained project suite separately. Acceptance requires both independent checks to pass; project-suite status, edits, shell failures, usage, and termination are reported separately. Raw transcripts and candidate trees remain under `.local/builder-transfer`. Do not publish those files.

From the repository root, with the pinned server healthy on `127.0.0.1:18475` and the `skills-handoff:offline` image available:

```sh
python3.11 evaluations/personality/transfer.py --dry-run
python3.11 evaluations/personality/transfer.py --raw .local/builder-transfer
python3.11 evaluations/personality/transfer_report.py evaluations/personality/transfer-results.jsonl
```

The cases reuse three small restored projects, one attempt per arm, and a single local model. The checked behavior is narrower than full maintenance quality: old/new grader success does not certify documentation, all project tests, or ABI compatibility. Docker or grader failures are infrastructure errors, not candidate failures.

The revised queue multiplier attempt illustrates why the old-behavior check matters: it rewrote validation and lost the top-level array check, so `{}` silently totals `0`. Both arms in the repeated CLI `--exclude` task failed the new independent check, even though the revised candidate passed its own maintained suite.

### Observed builder results

The answer-free [transfer scores](transfer-results.jsonl) replay through `transfer_report.py`. On the four fresh tasks, the old profile passed both independent checks in 2/4 cases and the revised profile in 1/4. Joint acceptance (both independent checks, project suite, and a maintained test edit) was 2/4 for old and 0/4 for revised. Neither arm passed the repeated CLI `--exclude` case. The table keeps the independent and project-suite results separate:

| Case | Old independent / suite | Revised independent / suite |
| --- | --- | --- |
| CLI `--exclude` repeat | fail / fail | fail / pass |
| Queue multiplier | pass / pass | fail / fail |
| CLI prefix | fail / fail | fail / pass |
| Library checked addition | pass / pass | pass / fail |
| Library decimal parsing | fail / fail | fail / pass |

The revised checked-addition implementation passed the independent behavior checks, but its maintained test wrongly expected `1,000,000,000 + 1,000,000,000` to overflow a 32-bit signed integer and read an uninitialized result. That sum is `2,000,000,000`, below the 32-bit signed maximum. The revised CLI prefix and decimal-parser project suites passed while the independent new-behavior checks failed, showing that a green maintained suite alone did not establish the requested behavior. One revised decimal-parser response truncated. These five paired tasks do not support a general profile effect.

## Lead review

`lead_review.py` compares only the orchestrator profile text at the same two revisions. No extra skill is supplied. Eight fresh, predeclared evidence-review cases ask the model to ACCEPT or RETURN an agent handoff and name one numbered decisive witness. Four should be accepted and four returned. Each decision has its witness in each of four positions once; each profile leads two cases of each decision. Only two of eight correct witnesses are the longest evidence item. The cases cover stale base revisions, conflicting reports, independent final-artifact checks, old versus new behavior, and failures outside the requested scope.

Both arms see identical case evidence and shared output instructions. Each call uses thinking mode, a 512-token reasoning budget, and a 2,048-token generation limit. Strict scoring requires the exact two-line decision and witness, a normal stop, and observed thinking mode. Decision-only scoring reads the first decision line independently of the witness. Request time, tokens, stop reason, and mode evidence are retained. Raw answers stay under `.local/personality-lead-review`; the replay writes answer-free score rows.

The first scheduled lead-review response in this session was lost before serialization because the runner used Python dictionary union on a Python 3.8 host. The raw file was still empty and no result was scored. The serializer was changed to `dict.update`, the invalid attempt was recorded privately, and the complete fixed schedule was restarted. This is an infrastructure restart, not a candidate failure.

### Observed lead-review results

The answer-free [lead scores](lead-results.jsonl) contain all 16 matched calls. Both profiles made the correct ACCEPT or RETURN decision in 8/8 cases, used the exact two-line format in 8/8, showed thinking mode in 8/8, and stopped normally in 8/8. Strict decision-plus-witness accuracy was 6/8 for each profile. They chose the wrong witness on the same two cases (`scope-regression` and `separate-constraints`), so the paired strict result is **0 revised wins and 0 revised losses**. Total tokens were 11,730 for the old profile and 11,882 for the revised profile; request time was 102.79 and 103.08 seconds respectively. These observations show no difference on this small fixed set. The decision-only result is ceiling-limited and does not establish that either profile would verify a real final artifact correctly.

```sh
python3.11 evaluations/personality/lead_review.py --dry-run
python3.11 evaluations/personality/lead_review.py --run --raw .local/personality-lead-review/raw.jsonl --scores .local/personality-lead-review/scores.jsonl
python3.11 evaluations/personality/lead_review.py --replay --raw .local/personality-lead-review/raw.jsonl --scores .local/personality-lead-review/scores.jsonl
```

These cases provide their own evidence and do not test live delegation, tool use, or the ability to find missing facts. The revisions differ in two orchestrator sentences; one model response per case and arm cannot establish a stable effect. Any result is descriptive and must be read alongside per-case paired outcomes, output-format failures, and mode checks.

## Hosted Codex check on two transfer cases

A separate four-trial check used `gpt-5.6-sol` at low reasoning effort through the existing `evaluations/navigation/autonomous.py:codex` helper. It ran `queue_multiplier` in revised then old order and `library_add` in old then revised order. Each trial used a fresh copy of the same restored `-role/create` seed and the exact transfer prompt concatenated after the pinned builder profile, full `evolve-software-contracts` skill, and shared `RULE`. Seed, task, and context hashes were checked against the local transfer run before launch. The helper invoked `codex exec --ignore-user-config --ephemeral --skip-git-repo-check -s workspace-write -m gpt-5.6-sol -c model_reasoning_effort="low" --json` with web search disabled and no approval prompts. Raw Codex events, final answers, tools, and candidate trees remain private under `.local/sol-transfer`; the [answer-free scores](transfer-sol-results.jsonl) retain checks, edits, usage, and wall time.

| Case | Builder | Independent old/new | Project suite | Tests edited | Input tokens (cached) | Output tokens | Seconds |
| --- | --- | --- | --- | --- | ---: | ---: | ---: |
| Queue multiplier | Revised | pass / pass | pass | yes | 111,207 (102,563) | 2,587 | 63.35 |
| Queue multiplier | Old | pass / pass | pass | yes | 93,867 (85,625) | 2,562 | 62.07 |
| Library checked addition | Old | pass / pass | pass | yes | 109,365 (100,175) | 3,276 | 75.24 |
| Library checked addition | Revised | pass / pass | pass | yes | 200,409 (188,334) | 4,684 | 106.67 |

The offline independent graders and maintained project suites passed all four final trees. Both queue candidates changed validation and added multiplier cases; both library candidates added the API and checked overflow. Inspection of the added tests found no evident bypass: the revised library test, for example, initializes a sentinel and checks that overflow leaves it unchanged. These are one attempt per arm on two small cases. Hosted Codex uses a different model, tool loop, and token accounting from the local Qwen trials, so these rows do not estimate a cross-model profile effect.

### Profile decision

Restore the three installed builder profile files to `c443aa6` and retain the orchestrator wording from `6137e53`. In the four fresh local Qwen transfer tasks, the old builder had two joint passes and the revised builder had none; the revised text also lost old queue behavior in one case. The four hosted Codex checks passed under both builder versions, so they do not provide a paired gain for the revision. These small single-attempt samples do not establish a general quality ranking. They give no evidence to retain the revised builder wording in the installed profile. The orchestrator was a separate change: its eight local evidence-review cases tied 6/8 on strict decision and witness accuracy, with no paired wins or losses, so this builder decision does not revert it.
