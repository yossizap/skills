---
name: bit-exact-verification
description: Verify exact fixed-point/RTL arithmetic and pipeline outputs against independent models, distinguishing specification conformance from characterization.
---

> **Wú zì qī yě** — 毋自欺也

Decide whether the reference represents the specification or a device. Never tune it to hide a mismatch.

# Bit-exact DSP and RTL verification

Use this for arithmetic, edge behavior and pipeline parity. For sample/metadata continuity through a transport, use [sampled-stream validation](https://github.com/yossizap/skills/blob/main/plugins/protocol-validation/skills/validate-sampled-stream/SKILL.md); load both only when the requested claim spans arithmetic and transport.

Choose whether the task establishes conformance to a specified algorithm or characterizes compatibility with an existing implementation. For conformance, derive the oracle independently from the requirements or trusted reference. For compatibility, document observed behavior and which quirks are intentionally preserved. Do not change the expected model to accept an unexplained RTL defect.

When translating clocked RTL, snapshot all registers before updating any stage. Nonblocking assignments in separate clocked blocks on the same edge read the same old state. Check an edge where upstream and downstream enables coincide, especially when the old and new values differ.

Apply each width or sign conversion where the hardware does, including on side outputs. Test both sides of a rounding boundary and the largest positive input.

Resolve the actual arithmetic variant, signed widths, intermediate growth, bit slices, rounding/tie rules, saturation versus wrap, update enables and overflow. Model the intended pipeline latency and data/control alignment. Exercise extremes, negative values, reset, first/last samples, enable gaps and backpressure.

For framed/image processing, determine required edge handling and startup history. Trace memories, address counters and FSM transitions when investigating mismatches, then decide whether the implementation or expectation violates the contract. An approximation and an exact algorithm need distinct claims. Edge-localized mismatches need an explanation; floating tolerances do not repair a bit-exact discrepancy.

Compare transaction-aligned outputs with an independent scoreboard, retaining input/output identities and the first divergent sample with context. Include an independently calculable vector or reference implementation when available. A generator that shares all formulas with the DUT can share its defects.

For executed checks, provide one reproducible command with meaningful counts and nonzero failure exit. Report algorithm correctness, implementation parity and transport/framing parity at their demonstrated scopes.
