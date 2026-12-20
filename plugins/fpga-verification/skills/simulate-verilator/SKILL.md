---
name: simulate-verilator
description: Lint and simulate RTL with Verilator using explicit clocks, reset, model substitutions, scoreboards and reproducible diagnostics.
---

> **Dào suī ěr, bù xíng bù zhì; shì suī xiǎo, bù wéi bù chéng** — 道虽迩，不行不至；事虽小，不为不成

Run the testbench to an observable completion condition and make a mismatch fail the run.

# Verilator simulation and lint

For a cycle prediction, look first for a runnable check that exercises the requested stimulus. If one is available, run it early and inspect its trace while locating the design. Distinguish testbench overrides from production parameters. Search for the interface or instance, open the wrapper and follow its selection into the implementation. A test width or depth may appear only at elaboration.

Keep pre-edge transfers and settled post-edge observations in separate columns. Compute every register’s next value from the same old state, then commit together. Check the first edge where a stall starts or ends, including cycles with no transfer. For a read-only prediction, give the requested trace and label any untested assumptions.

Resolve the executable/version, language, top, exact source list, includes/defines, parameters and vendor models. Use the maintained runner. Lint the actual elaborated configuration and triage width, implicit-net, latch, multiple-driver and loop warnings. Scope waivers to understood causes; a global `-Wno-fatal` does not establish a clean result.

For a C++ harness, drive inputs and evaluate combinational logic before capturing the handshake at the active clock edge; update the clock and evaluate sequential outputs according to the selected API. Keep model time, clock schedules and trace timestamps consistent. Check the selected release's timing support rather than assuming modern `--timing` behavior exists in older versions. If an older release lacks
`--build`, generate the model with `--cc --exe` and invoke its generated makefile
separately using the maintained build runner. For cocotb, use its simulator-specific timing discipline.

Declare reset duration and initial-state behavior. Fast/two-state initialization can hide reset dependence and X propagation; use appropriate initialization variation, assertions and another simulator when a claim depends on four-state behavior. A behavioral dual-clock FIFO or primitive replacement changes the evidence scope; list which production module is replaced and what it cannot establish.

Use an independent transaction scoreboard and per-cycle monitors where the interface needs them. Exercise directed boundaries and seeded stalls, simultaneous push/pop, reset while pending and packet endings. Count checked transactions, retain seeds and stop on bounded watchdog expiry. Host traffic routed into the simulated production boundary is stronger integration evidence than an isolated register-array model, with the remaining stubs declared.

Keep build directories distinct across source options and tool versions. Preserve logs, failure input and a narrow VCD/FST trace when supported; avoid tracing every signal for long regressions. Coverage reports help locate unexercised logic but do not prove functional correctness. Tune compilation versus run time only for repeated workloads with measured evidence.

For executed runs, return command/configuration, checked counts, seed, result, warnings and model exclusions. Consult the installed help first and [the staged runtime guide](https://verilator.org/guide/latest/simulating.html) for version-dependent simulation, tracing and coverage behavior.
