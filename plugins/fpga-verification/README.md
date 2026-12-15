# FPGA Verification

RTL simulation, stream contracts, exact arithmetic, CDC and host/FPGA integration.

## When to use

Choose by what the user needs to establish. Answer simple width conversions directly.

- For a disputed command contract, define when the device commits the operation and whether retries are safe. For an existing API, trace a transaction through the transport and simulated RTL.
- For a missed beat, check the stream handshake. Choose a simulator skill first only when building, driving or sampling the simulation is the problem.
- For a numerical mismatch, check the expected bits and latency before changing the harness.

## Skills

| Skill | Use for |
|---|---|
| [cocotb-testbench](skills/cocotb-testbench/SKILL.md) | Create self-checking cocotb RTL tests with explicit sampling phases, independent oracles, randomized stalls and recovery checks. |
| [axi-stream-verification](skills/axi-stream-verification/SKILL.md) | Design and verify AXI-Stream interfaces correctly - handshake stability rules, stable-by-construction output patterns, protocol monitors, backpressure testing. |
| [bit-exact-verification](skills/bit-exact-verification/SKILL.md) | Verify exact fixed-point/RTL arithmetic and pipeline outputs against independent models, distinguishing specification conformance from characterization. |
| [cdc-formal](skills/cdc-formal/SKILL.md) | Check CDC logical protocols with explicit asynchronous clock assumptions, reset models and scoped SymbiYosys evidence. |
| [modelsim-headless](skills/modelsim-headless/SKILL.md) | Automate ModelSim or Questa simulation with explicit libraries, data files, failure exits and checked completion. |
| [simulate-verilator](skills/simulate-verilator/SKILL.md) | Lint and simulate RTL with Verilator using explicit clocks, reset, model substitutions, scoreboards and reproducible diagnostics. |
| [verify-host-rtl-integration](skills/verify-host-rtl-integration/SKILL.md) | Test real host API and transport code against RTL simulation while separating modeled peripherals, transport delivery and application behavior. |
| [define-host-fpga-transactions](skills/define-host-fpga-transactions/SKILL.md) | Define or debug host/FPGA command contracts across staging, commit, FIFO acceptance, execution, replies, retries and reset. |

## Usage

For a last word that changes under backpressure, start with AXI-Stream verification. If the checker might be reading the wrong clock phase, consult the [cocotb timing model](skills/cocotb-testbench/references/cocotb-timing.rst). For Verilator trace or runtime flags, check the installed version and the [simulation guide](skills/simulate-verilator/references/verilator-simulating.html).

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Select the actual simulator/formal tool and declared models/stubs. Clocked logic tests do not establish analog CDC or physical board qualification.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
