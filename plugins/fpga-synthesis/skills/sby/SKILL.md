---
name: sby
description: Run SymbiYosys bounded checks, proofs and covers with explicit assumptions, clock models, solver identity and trace review.
license: ISC
metadata:
  upstream-version: "0.50"
---

> **Duō wén quē yí, shèn yán qí yú** — 多闻阙疑，慎言其余

Read the task mode, depth and assumptions before interpreting a passing result.

# SymbiYosys RTL properties

Find the maintained formal harness first. Identify the SBY, Yosys and solver executables and versions; this skill does not install them. Record source/top, reset model, clocks, input assumptions and the property under test. Use a solver available in the selected runtime.

A multi-task file uses task tags, each on its own task line:

```ini
[tasks]
bmc
prove
cover

[options]
bmc: mode bmc
prove: mode prove
cover: mode cover
depth 20

[engines]
smtbmc z3

[script]
read -formal top.sv
prep -top top

[files]
top.sv
```

Run `sby design.sby bmc` to select one task. `-d DIR` chooses a single-task work directory; `--prefix DIR` chooses a work-directory prefix for multiple tasks. `-f` deletes existing work, so use a new directory or the owner's retention policy. Check `sby --help`: `-t` uses a temporary work directory, `-T TASK` adds a task, and current upstream uses `--dumpcfg`/`--dumptasks`. A normal `task:` prefix includes tagged lines; `~task:` excludes them.

BMC PASS establishes the configured bounded check. A completed proof applies under its assumptions and clock/reset model. Cover finds a witness, not a universal guarantee. UNKNOWN, ERROR, timeout and an unfinished induction are unproven. Inspect failure traces to distinguish RTL defects, property mistakes and incorrect environments. Do not add assumptions on internal state just to eliminate a failure; derive auxiliary invariants and justify environment constraints independently. Use reachability covers and a deliberately false control to expose vacuous or disconnected checks when validating a new harness.

For two-design equivalence, construct the correspondence/miter and assertions explicitly or use the maintained Yosys equivalence flow. `mode prove` alone does not compare designs. For CDC work, model permitted clock schedules; synchronized-clock proofs have narrower scope than arbitrary asynchronous operation.

See [SBY syntax](https://raw.githubusercontent.com/YosysHQ/sby/main/docs/source/reference.rst), [CLI notes](references/cli-cheatsheet.md), [failure diagnosis](references/error-recipes.md) and [upstream references](references/docs-index.md). The counter example includes a reachable false assertion and a positive control; the runner verifies their expected status.
