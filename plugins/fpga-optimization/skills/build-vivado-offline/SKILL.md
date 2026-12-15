---
name: build-vivado-offline
description: Build and diagnose offline Vivado projects with reproducible source, constraints, generated IP and implementation evidence.
---

> **Fán shì yù zé lì, bù yù zé fèi** — 凡事豫则立，不豫则废

Check the toolchain, device support and local inputs before starting a long build.

# Build an offline Vivado design

Find the owning project's build entry point, staged tool runtime and reference index. Resolve exact part, top, source revision and local changes, XDC, tool release and generated IP versions. Keep a supported baseline and a tool-version migration distinct; preserve each one's input identity and build status.

Use installed Tcl help and release-matched synthesis, implementation, constraints and IP documentation. Search a local index when provided and rebuild it when its corpus changes. Cite revision and section/page for tool-specific decisions. Device manuals are task-dependent references for primitives, architecture and electrical/timing details.

For a headless Tcl run or an out-of-context estimate, read [batch and OOC details](references/batch-and-ooc.md). This covers error propagation, missing-path checks and estimate scope within this same workflow.

Use a fresh job directory or the project's deliberate incremental workflow. Record generated IP identity, generation settings, source/configuration changes, commands and logs. An installation probe establishes tool availability; it does not qualify the design.

For scoped RTL simulation or Verilator tests, declare the source list, test seed and vendor-IP models or stubs. State which behavior a stub excludes. Follow the actual Vivado project through synthesis and implementation for implementation claims. Inspect inferred resources, clock constraints, unconstrained paths, timing results and relevant critical warnings. Carry a timing waiver only with its documented target and rationale; do not inherit it from another board or build.

Retain reports and the selected image hash with the job identity. Report simulation, synthesis, routed implementation and physical qualification at their demonstrated scope. Use the project's deployment procedure when hardware work is requested.
