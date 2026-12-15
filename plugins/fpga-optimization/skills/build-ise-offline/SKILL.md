---
name: build-ise-offline
description: Build, simulate and implement FPGA designs with offline Xilinx ISE, including external synthesis and hierarchical netlist integration.
---

> **Fán shì yù zé lì, bù yù zé fèi** — 凡事豫则立，不豫则废

Check the toolchain, device support and local inputs before starting a long build.

# Build an offline ISE design

Locate the owning project's maintained runner and tool runtime. Resolve the ISE release, exact part/package/speed grade, source revision and changes, top module, source list and UCF. Use the installed tool help and release-matched tool manuals for command behavior. Consult device manuals when a primitive, timing characteristic or physical constraint requires them.

Stage a fresh project directory for each independent job. Reused ISE projects can retain stale source lists and settings when a wrapper configures them only at creation. Preserve source/configuration identity, commands, logs, output hashes and reports. For concurrent jobs, isolate writable state and budget memory and CPU resources for implementation peaks.

Resolve HDL support separately for simulation and synthesis. A simulator accepting SystemVerilog does not establish XST support. When using Yosys or another external synthesizer, identify its version, target technology, libraries and output format explicitly; check options against that executable's help.

For a hierarchical netlist, distinguish a standalone top-level smoke build from integration into the parent. Match child ports, widths, clocks, reset behavior and target part; inspect parent linkage, black boxes, inferred buffers and implementation results. XST's I/O-buffer setting matters for an internal child: verify the release's `-iobuf` behavior before synthesis. Do not assume a netlist converted between formats preserves the intended integration.

Inspect synthesis warnings for implicit nets, truncated ports and unexpected inference. Follow synthesis through translation, mapping and routing as required by the claim. Read resource reports, routed timing, constrained and unconstrained clock/path coverage, and relevant warnings. A successful bitstream command does not establish timing closure.

For SmartGuide experiments, verify MAP and PAR configuration and compatibility with other selected implementation options in the release-matched tool guide. Compare the actual source/netlist and constraints with the guide baseline. A guide that passes for another design provides no timing guarantee. Keep simulation, implementation and physical qualification results separate.

Return the selected inputs, tool identity, commands, report locations, artifact hash and remaining failures or untested stages. Use the owner's hardware procedure when deployment is requested.
