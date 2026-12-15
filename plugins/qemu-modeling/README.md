# QEMU Modeling

QEMU register contracts, peripheral/board models, TCG, build, debugging and verification.

## When to use

The change belongs to a QEMU device, machine, guest ISA or host backend.

## Skills

| Skill | Use for |
|---|---|
| [qemu-register-extraction](skills/qemu-register-extraction/SKILL.md) | Use to extract a source-cited QEMU register and behavior contract from drivers, datasheets, firmware, device trees, runtime traces, and SVD, IP-XACT, SystemRDL, or vendor regfiles before modeling a hardware block. |
| [qemu-peripheral-modeling](skills/qemu-peripheral-modeling/SKILL.md) | Use for QEMU peripheral, accelerator, MMIO, qdev, or SysBusDevice modeling with register contracts, an explicit register framework decision, and qtest-backed verification. |
| [qemu-board-modeling](skills/qemu-board-modeling/SKILL.md) | Use for QEMU board and SoC topology, memory map, boot policy, FDT/ACPI, and IRQ wiring modeling with proportional qtest verification; peripheral device behavior belongs to qemu-peripheral-modeling. |
| [qemu-build](skills/qemu-build/SKILL.md) | Use for configuring, reusing, building, or diagnosing named QEMU build directories under source-root builds/, including target-specific, debug, sanitizer, and trace configurations. |
| [qemu-boot-run](skills/qemu-boot-run/SKILL.md) | Use when the QEMU binary and boot inputs are selected and one reproducible QEMU run must be constructed, logged, timed out, and classified by explicit success or failure markers. |
| [qemu-qtest](skills/qemu-qtest/SKILL.md) | Use for QEMU qtest design, registration, execution, debugging, and immediate evidence capture for device, board, QMP, timer, IRQ, DMA, and memory behavior. |
| [qemu-model-verification](skills/qemu-model-verification/SKILL.md) | Use when existing qtest, trace, log, replay, boot, or workload evidence must be evaluated against one falsifiable QEMU device, board, TCG, or runtime claim as PASS, FAIL, or INCONCLUSIVE. |
| [qemu-debug](skills/qemu-debug/SKILL.md) | Use when QEMU crashes, asserts, or hangs, when a guest stalls before a boot marker, or when device, board, TCG, or replay behavior is suspected; debug with host gdb/lldb, the gdbstub, logs, traces, and replay. |
| [qemu-tcg-frontend](skills/qemu-tcg-frontend/SKILL.md) | Use for adding, reviewing, or debugging guest ISA decode and translation in a QEMU TCG frontend, including feature gates, exceptions, PC/TB behavior, and focused instruction tests. |
| [qemu-tcg-backend](skills/qemu-tcg-backend/SKILL.md) | Use for adapting a QEMU TCG host backend, including optional op support, constraints, register allocation, host code emission, qemu_ld/st, atomics, vectors, and native-versus-fallback verification. |
| [qemu-codebase](skills/qemu-codebase/SKILL.md) | Locate QEMU maintainers, architecture owners and appropriate development entry points. |

## Usage

Example task: “Model the documented register behavior and add a focused qtest.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Use the selected QEMU checkout/build target and source-cited model contract. qtest, boot, guest and physical-device evidence have different scope.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
