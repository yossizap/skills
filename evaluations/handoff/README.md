# Can another agent use the repository?

Each creator starts in an empty temporary directory with the builder profile. One creator per task also receives the entire relevant SKILL.md. Each consumer gets a fresh home, a new session, a copy of the creator's files and a new request. No transcript, creator summary or separately supplied skill crosses that boundary. Instructions written into the repository travel with the files. These are source snapshots without Git metadata. The experiment does not test actual commits or a push.

| Task | Creator skill | Independent check |
|---|---|---|
| Queue validator | organize-agent-ready-repository | Invalid jobs, duplicate IDs, integer semantics, then disabled jobs and invalid flags |
| C++ library | modern-cpp | Build, install, relocate, remove sources and build tree, then compile and run an external client |
| Python command | modern-python | Build wheel offline, install without dependencies into an empty environment, remove sources, check errors and duplicate lines |

## Reproduction

Run `python3 evaluations/handoff/report.py` for saved usage totals. Read four saved pairs in `decisions.jsonl` for writing, debugging, setup and diagram decisions. The live runner also includes a new commit-subject prompt without a saved result. These short questions use a separate empty-context comparison without the builder profile.

For fresh runs use Python 3.11, an authenticated Codex CLI with GPT-5.6 Sol low access, CMake, a C++ compiler and a Python environment with recent pip supporting --python, setuptools and wheel. Both collection commands consume account quota. Choose unused paths outside the checkout.

```sh
work=$(mktemp -d)
python3.11 evaluations/handoff/run_pairs.py "$work/projects"
python3.11 evaluations/handoff/decisions.py "$work/answers.jsonl"
python3.11 evaluations/handoff/grade.py "$work/projects"
python3.11 evaluations/handoff/report.py "$work/projects" > "$work/usage.json"
```

Review generated code before grading in an isolated environment. The grader executes generated build scripts and commands. It uses a separate temporary path containing a space and disables pip index access. Check each PASS or FAIL and read the generated instructions separately. The grader expects one nested CMake project declaring the demo target. Inspect alternative layouts before concluding a project failed. Raw workspaces, transcripts and machine paths stay local.

The trial alternates creator order across tasks and runs three pairs concurrently. A pair has one observation per condition. Token totals include cached input and output across calls. Times are sums of session durations under contention. Neither measure establishes a billing or speed advantage. Results cannot isolate personality changes, automatic discovery or the effect of giving a consumer its own skill.

## Reuse the same creators

```sh
work=$(mktemp -d)
python3.11 evaluations/handoff/restore.py "$work/seeds"
python3.11 evaluations/handoff/run_pairs.py "$work/repeat" "$work/seeds"
python3.11 evaluations/handoff/grade.py "$work/repeat"
```

The pilot and repeat share six creator sessions. Two pilot consumers searched the parent directory for instruction filenames. The repeat used a separate empty parent per workspace and omitted the baseline C++ creator's ignored install and consumer build directories. The grader builds the wheel with the provisioned build interpreter before installing it into the empty environment. It accepts either a new consumer or an updated example. Neither grader adjustment changes the required outputs. After collection we clarified that a single documented command rarely warrants a new skill. The stored source trees preserve the earlier behavior.

## Observations

Both queue creators chose Mermaid and added a local skill. The assisted creator provided a task map and imported AGENTS.md from CLAUDE.md. The other duplicated the owner and verification rules in both files. Both Python creators used setup.cfg and setup.py with a Conda environment definition. We tested wheel installation, not Conda resolution. Both C++ creators supplied package exports and standalone examples.

Both documentation answers kept a phase as the actor. Both identified the invalid invocation and stale report, and both chose Draw.io for explicit diagrams.net editing. The assisted environment plan included a separate installed consumer. The baseline introduced channel publishing. These are qualitative observations. The setup question requested a plan, so no Docker image was built in that pair.

The documentation skill changed after these trials. Treat the saved responses as historical examples.

## Results

All six creator snapshots and all six consumer submissions in each round passed the independent functional checks. The repeat used the same creators. For the three creators, total tokens rose from 310,921 to 466,916 with supplied skills. For their repeat consumers the totals were 355,498 and 364,408. Excluding cached input those consumer totals were 39,694 and 39,389. No consistent saving was demonstrated.

## Maintenance with shorter requests

The six restored projects each receive a fresh pair of GPT-5.6 Sol low sessions.
Both use the builder profile. Only one receives `evolve-software-contracts`.
The requests specify behavior and omit reminders about documentation, regression
tests and downstream verification. This command consumes Codex quota.

```sh
work=$(mktemp -d)
python3.11 evaluations/handoff/restore.py "$work/seeds"
python3.11 evaluations/handoff/maintenance.py "$work/seeds" "$work/sol" --sol
```

Use the offline grader below with `$work/sol` in place of `$work/on`.
The recorded run used two concurrent workers. The public runner executes
the same requests sequentially. Both arms passed all six functional checks.
The tasks share three project families, with one observation per condition
per source tree. The small token difference does not establish a saving.

| Builder | Checks passed | Uncached input plus output | Summed seconds |
|---|---:|---:|---:|
| Alone | 6/6 | 87,274 | 460 |
| With skill | 6/6 | 86,578 | 498 |

`report.py` recomputes usage from `maintenance.json`. The functional results
are observations from the live trial. Regrading requires the generated
projects from a new run. No local transcripts or model credentials are needed
to replay the usage totals.

## Local maintenance and handoff trials

Use Python 3.11, Docker and a llama.cpp chat server on loopback port 18475.
Load one model with a 32K context and a chat template supporting
`enable_thinking`. Check the returned `thinking_seen` flags before interpreting
the two modes. The runner retains final responses, tool observations and usage.
It discards the separate reasoning field.

Use a local image with Bash, coreutils, Python, pip, venv, setuptools, CMake,
Make and a C++ compiler. Stage the package build requirements in a local wheel
directory and set `PIP_FIND_LINKS` in the image. Test wheel creation and a
downstream CMake build with networking disabled first. Supply your image
name with `--image`. The example assumes it is tagged `skills-handoff:offline`.

```sh
work=$(mktemp -d)
python3.11 evaluations/handoff/restore.py "$work/seeds"
for mode in off on; do
    flag=
    if [ "$mode" = on ]; then flag=--thinking; fi
    python3.11 evaluations/handoff/maintenance.py "$work/seeds" "$work/$mode" --handoff $flag
done
```

Each maintenance pair uses identical creator files and project instructions.
The final directory suffix selects builder alone or builder with the full
`evolve-software-contracts` instructions. The middle label describes the
creator. The tasks add prerequisite validation, an installed range API and
repeatable line exclusions. Optional handoff trials give the skill only to the
creator. A fresh consumer inherits the files, including local instructions.
Compare maintenance arms separately from creator effects.

The shell starts each action in /project with private persistent project and
scratch directories. Each turn receives the active task after command output.
A trial stops on DONE, truncation, two identical consecutive actions with identical output, or 12 turns. Thinking mode requests a 512-token reasoning budget per action within a 6,144-token generation limit. Check the server's template support before comparing results. Grade the resulting files even
when the agent declares success or exhausts its turns. After reviewing the
generated files, run each mode separately in a disposable environment.

```sh
docker run --rm --network none --cap-drop ALL --user "$(id -u):$(id -g)" \
    -e HOME=/tmp -e PIP_NO_INDEX=1 -v "$PWD/evaluations/handoff:/checks:ro" \
    -v "$work/on:/results:ro" skills-handoff:offline \
    python /checks/grade_maintenance.py /results
```

Check for nested projects and missing build prerequisites before attributing
a failed grade to the model. Functional checks cover specific inputs and
installed consumers. They do not certify ABI compatibility, documentation
quality or useful regression coverage. Review those separately.
