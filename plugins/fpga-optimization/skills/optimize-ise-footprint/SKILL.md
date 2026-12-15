---
name: optimize-ise-footprint
description: Measure and improve FPGA LUT, slice, BRAM or DSP use in Xilinx ISE builds, preserving functional behavior and target timing through matched reports.
---

> **Qiáng běn ér jié yòng** — 强本而节用

Count the resources saved on the same target and check whether timing or behavior paid the price.

# Optimize an ISE FPGA footprint

## When to use

A target ISE build exceeds a resource limit or needs an evidence-backed area reduction.

## Prerequisites

Resolve the actual FPGA family, part/package/speed grade, board revision, source revision, tool release, constraints and maintained build entry point. Locate the project's resource reports, simulation tests and family-matched manuals. Use the owning project’s footprint procedure when one exists.

## Workflow

Pick the limiting resource from MAP and post-route reports. State one proposed change and the correctness oracle. Preserve a baseline source/configuration identity and compare matched builds with the same target, constraints and tool settings except for the intended change.

Report LUTs, occupied slices, distributed RAM, block RAM, DSP use and timing as applicable to the family. A block RAM reduction may increase slice pressure. Check the mapped implementation rather than assuming a source-level simplification reduces area.

For generated DSP, preserve fixed-point behavior, update rate, latency, interfaces and state. For a multichannel sweep, record required simultaneous updates, burst length, spectral error and channel count. Inspect the actual generated XST defines and parameter values. A presence-tested Verilog define is disabled by omitting it; defining it as zero still satisfies an ifdef.

Run the relevant functional simulation, synthesis and implementation checks. Inspect routed clock coverage and timing warnings before promoting a MAP reduction to a deployable image. Use target hardware evidence for a claim that depends on actual board behavior.

## Expected output

Record baseline and candidate identities, commands, resource/timing reports, correctness checks, run time, relevant warnings and the retain/reject decision.

## Limitations

ISE and Vivado have different build interfaces and reporting conventions. Choose the manual for the actual tool and family. Simulation, synthesis, routed implementation and hardware results each support their recorded scope.
