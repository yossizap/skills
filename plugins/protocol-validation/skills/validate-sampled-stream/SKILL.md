---
name: validate-sampled-stream
description: Validate sample and metadata continuity, framing, units and sequence across a generator, transport, decoder or consumer.
---

> **Xún xù jiàn jìn** — 循序渐进

Find the first discontinuity and check sequence numbers, sample counts and metadata on each side.

# Validate sampled stream

## When to use

Numeric output or continuity changes across synthesis, framing, transport or consumption.

## Prerequisites

An independent expected value or receiver, an input fixture and the sample/sequence convention.

## Workflow

Identify the independent oracle and the time, phase, sample or sequence convention. Use a known signal or recorded fixture with an independently calculable value. For a synthesizer check epoch, phase continuity, units, sign, sample rate and reset. Check exact packed bytes where specified and declared tolerances for floating outputs.

For exact fixed-point/RTL arithmetic and pipeline parity, use [bit-exact verification](https://github.com/yossizap/skills/blob/main/plugins/fpga-verification/skills/bit-exact-verification/SKILL.md). This workflow owns sample/metadata continuity and framing. Combine them when the claim crosses that boundary; transport checks alone do not require an arithmetic investigation.

Trace metadata alongside samples through file or framed transport. Reconcile payload bytes, channel count, sample format, sequence, first sample and gaps. Exercise a partial final batch, a gap followed by a further call, sequence wrap where applicable, and a stop/restart. Distinguish tracker recovery from a receiver that intentionally terminates after the first fault. Verify who owns buffered data and how a slow or disconnected consumer affects the timeline.

Separate a file-format pass, a transport continuity pass, numeric parity, and successful decoding by an independent receiver. Keep hardware- or protocol-specific claims with their own target evidence. For presentation changes use the shared measurement-view procedure.

## Expected output

Report the input identity, byte and sample accounting, numeric comparison, gaps, reset behavior and consumer evidence.

## Limitations

A transport test and an independent receiver observation establish different portions of the output contract.

## References

Read [sources and offline references](references/sources.md) for the applicable architecture, standard or API.
