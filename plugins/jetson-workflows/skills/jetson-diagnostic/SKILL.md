---
name: jetson-diagnostic
description: Collect and interpret a read-only Jetson identity, memory, thermal, power and process snapshot with explicit unavailable fields.
---

> **Shí shì qiú shì** — 实事求是

Record the module, software image, power mode and workload before comparing symptoms.

# Jetson diagnostics

Resolve the intended target and actual L4T/JetPack/SoC from available system evidence. Use the retained `scripts/snapshot.sh` for a bounded JSON snapshot, `scripts/mem_summary.sh` for a compact view, and their --help for options. Run with bash from this skill directory or an absolute script path; helpers are packaged together.

Keep missing, unsupported, permission-limited and measured-zero fields distinct. These scripts support several runtime surfaces but do not establish every field on every old Jetson generation. On a host/container, report what is actually visible; a non-Jetson rejection is not a board diagnosis.

Use identity, clocks/thermal/power state, memory sources and process information to select the next question. Do not stop services, drop caches, change power modes or tune clocks as part of a read-only snapshot. Script absence or an unreadable node remains an evidence gap.

See [runtime interpretation](references/runtime-interpretation.md). State source/time, target identity, useful observations and unavailable fields. No local hardware observation is claimed merely because the scripts were imported.
