---
name: axi-stream-verification
description: Design and verify AXI-Stream interfaces correctly - handshake stability rules, stable-by-construction output patterns, protocol monitors, backpressure testing. Use when writing RTL with valid/ready handshakes, reviewing AXI-Stream code, or chasing data corruption between streaming blocks.
---

> **Míng bù zhèng, zé yán bù shùn** — 名不正，则言不顺

Count a transfer only on an edge where both VALID and READY are asserted. Check that stalled data stays stable.

# AXI-Stream correctness

Apply AXI-Stream rules to interfaces that actually claim that contract. For another
ready/valid protocol, resolve its stated behavior before applying AXI-specific constraints.

When tracing a pipeline, mark each boundary’s transfer from the same pre-edge snapshot. A stalled output can coexist with a write into spare storage. Check the actual ready logic before allowing a full buffer to accept a replacement on a read. Track each accepted beat through delivery, flush or discard.

## The two contract rules

1. **Master stability:** once `tvalid` is asserted, `tvalid` must stay
   high and `tdata`/`tlast`/`tkeep` must not change until a clock-edge handshake accepts the beat, except for the specified reset behavior. Violation symptom: words silently lost or duplicated - but only
   when the sink stalls, so it escapes any test that holds `tready=1`.
2. **No combinational valid-from-ready:** `tvalid` must never be derived
   from `tready`. A "sync join" that gates valid with the sinks' readies
   is illegal; downstream IP (e.g., CIC/FIR compiler cores) mis-samples
   under it and produces garbage that looks like a DSP bug, not a
   handshake bug. If one sample must feed two sinks, hold it in a
   register per sink with an independent valid, and reload when both have
   accepted.

## Stable-by-construction design patterns

- **Mux outputs combinationally from state that only advances on
  handshake.** If `tdata` is a function of (FSM state, latched registers)
  and the FSM moves only on `tvalid && tready`, the stability rule cannot
  be violated. This is safer than registered outputs, where the
  data-advance logic must separately check `tready` in every path (the
  classic bug: an output register indexed by a counter that increments on
  a mis-sampled ready).
- **Pass-through coupling** (`m_tvalid = s_tvalid`, `s_tready = m_tready`)
  is legal and zero-latency, but creates a combinational ready path across
  the block; budget for a register slice / skid buffer on long chains or
  high clocks.
- **Latch multi-word fields atomically.** Anything serialized over
  several beats (timestamps, headers) must come from one snapshot taken
  at a defined instant, never sampled live per beat - a live counter
  tears across words.

## Verification requirements

- **Check stability while stalled.** For a testbench, a portable
  monitor compares the current beat with the previous one if the previous
  cycle stalled, including the release edge. Honor reset and flush semantics.
  Clocked immediate checks can flag violations with `$error` in simulation.
- **Include directed and/or randomized stalls in the relevant interface tests.**
  Always-ready tests cannot expose stalled-output mutation; prolonged and boundary-aligned
  stalls are useful alongside seeded random patterns. A fixed ready probability is not a requirement.
- **Also toggle backpressure across multi-cycle output structures**
  (header sequences, trailers): the highest-risk cycles are transitions
  between FSM phases, where a stalled word gets overwritten by the next
  phase's data.
- Document pulse outputs (single-cycle strobes with no ready): state
  explicitly that a consumer must register them, and what happens to
  in-flight grouped data when an error strobe fires.
