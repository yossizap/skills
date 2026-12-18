# Autonomous maintenance follow-up

This follow-up tests whether the maintained builder role helps an agent update an existing project when the `evolve-software-contracts` skill is already present. The paired arms are `skills` (skill text alone) and `combined` (current builder profile plus the same skill). Both receive the same task, restored `-role/create` seed, and common rule text. The tasks add queue prerequisites, `pulse::try_clamp`, or CLI `--exclude` while preserving prior behavior. All six trials use thinking mode; the order reverses for the library pair. Each trial gets up to six tool turns and a 4,096-token generation limit per turn.

The seeds come from the saved creator trees in `evaluations/handoff/creators.json` via `restore.py`. The pilot hashes each seed, task, and context, checks that each unchanged seed passes the old creation grader and fails the new maintenance grader, then copies it for each arm. A completed cell can be resumed only when those hashes and the model label match. An existing partial trial directory requires manual inspection. The model can edit and run commands only inside an offline Docker project; it has no network. Grading runs separately in low-resource Docker containers with read-only candidate mounts, no network or capabilities, and an executable temporary filesystem for build and install checks. The [explicit grader self-test](check_maintenance_grader.py) verifies old-pass/new-fail seeds and old-pass/new-pass temporary controls for all three tasks before collection.

Acceptance requires both graders to pass. The old grader checks the original creation behavior; the new grader exercises fixed maintenance cases through an outside consumer. This is manual functional grading against those fixtures. The score does not require every test or documentation change requested in the task. The library check compiles a fresh downstream consumer after relocating the installed package, but it does **not** verify binary ABI compatibility with an old compiled consumer. A single local model, three reused seeds, and one attempt per arm cannot establish a general role effect.

## Reproduce

Use Python 3.11 or newer, Docker, the `skills-handoff:offline` image, and the same Qwen3.5-9B Q4_K_M model and llama.cpp server settings documented in the [personality pilot](README.md#run-and-replay). The model SHA-256 is `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8`; the reference llama.cpp runtime commit is `4e97ac86ebe2c4cb8212d98d2641ad6768810896`. Start the server on loopback port 18475 in another terminal. From the repository root:

```sh
docker build -t skills-handoff:offline - < evaluations/ci/Dockerfile
python3.11 evaluations/personality/check_maintenance_grader.py
python3.11 evaluations/personality/maintenance_pilot.py --dry-run
python3.11 evaluations/personality/maintenance_pilot.py --raw .local/personality-maintenance --scores .local/personality-maintenance/scores.jsonl --model Qwen3.5-9B-Q4_K_M
python3.11 evaluations/personality/maintenance_pilot.py --raw .local/personality-maintenance --scores .local/personality-maintenance/scores.jsonl --regrade .local/personality-maintenance/regraded.jsonl
python3.11 evaluations/personality/maintenance_report.py evaluations/personality/maintenance-results.jsonl
python3.11 evaluations/personality/check_project_tests.py --raw .local/personality-maintenance
```

Keep `.local/personality-maintenance` private because it contains agent transcripts and candidate trees. After a complete run, review and copy its answer-free `scores.jsonl` to [maintenance-results.jsonl](maintenance-results.jsonl). The retained [maintenance report](maintenance-results.md) summarizes all six cells; `maintenance_report.py` validates and replays the JSONL. Counts of edits, tool calls, failures, tokens, and termination describe observed behavior, while acceptance comes from the independent old and new graders.

The initial maintenance grading container mounted `/tmp` without executable permission, so build and installed-entry-point checks could fail for infrastructure reasons. The corrected grader uses an executable temporary mount. `--regrade` validates saved identities, hashes, and trial metadata, then writes a **new** score file from the same candidate trees without another model call. Review that file before publishing the retained JSONL. The unchanged seed and positive controls were rerun after the correction. The local candidate source trees are not committed, so project-suite results require the private trial directory or a fresh run.

## Post-hoc project-test check

The optional `check_project_tests.py` copies each final project to a fresh writable filesystem inside offline Docker, excludes generated build and virtual-environment artifacts, and runs its own documented tests. This check was added after the model run. It is separate from the fixed old/new grader contract: four of six cells passed both graders, while only **one of six** passed its maintained project suite. Every final project edited its README and test file, but those edits are not accepted merely because the grader passed.

| Task | Skills project suite | Combined project suite | Observed issue |
| --- | ---: | ---: | --- |
| Queue | 16/19 | 8/14 | Skills rejects valid forward references and chains, including a 5,000-job chain. Combined accepts invalid dependency forms, cycles, duplicate references, self references, and unknown IDs. |
| CLI | 7/8 | 7/7 | Skills test expects two retained lines when all three lines have stripped content `keep` and `--exclude` is `keep`; that expectation contradicts the task rule. Combined suite passes. |
| Library | 0/1 | 0/1 | Skills tests expect a reversed-bounds call to change the result. Combined test helper compares against an uninitialized output variable. Both test suites fail despite passing the independent consumer fixtures. |

These observations diagnose the project tests and specific behavior, not a measured improvement from the role text. A narrow builder instruction to test in a future matched run is: derive the expected result from the contract before writing a test; use concrete input and output plus a sentinel for unchanged state; after the last edit, run maintained tests and the public consumer, and report any mismatch before claiming completion. Its benefit is untested here.
