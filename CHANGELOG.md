# Release notes

## Unreleased

- Add runnable API teaching and acceptance procedure skills. Include offline evidence, recovery, visualization and discovery exercises.

## v0.3.0

- Qualify the public installer and offline consumers on version tags. Run optional [CPU benchmarks](evaluations/ci/README.md) from GitHub Actions.
- Add four PCB workflows for placement, mechanical fit, schematic readability and routing evidence.
- Check design feasibility, verify changes through installed consumers and keep shared guidance separate from project instructions.
- Expand offline Vale suggestions for commit subjects and maintained documentation.
- Add [handoff and maintenance trials](evaluations/handoff/README.md) and [PCB decision checks](evaluations/pcb/README.md).

## v0.2.0

Run Linux validation on Ubuntu 24.04 with Python 3.8 and 3.12.

## v0.1.0

First packaged release of Engineering Skills. The [catalog](CATALOG.md) contains 144 skills in 30 bundles. The local installer supports Codex, OpenCode, Oh My Pi and Claude Code. The Claude-specific `spec-to-code-compliance` bundle retains upstream version 2.0.2. OpenCode and Codex also have seven selectable roles.

- [Install locally](README.md#installation-and-host-behavior) and inspect the dry run before resolving conflicts. Global routing is separate and optional.
- [Replay the published evaluations](evaluations/README.md) without a model. Live runners cover routing, editing, engineering cues, source navigation and implementation. The [autonomous comparison](evaluations/navigation/AUTONOMOUS.md) records tool use and hidden checks separately.
- [Review compatibility](docs/compatibility.md) before installing integrations. Skill installation does not provision compilers, external services, Vale, model access or a full documentation mirror.
- [Find upstream documentation](docs/reference-sources.md) using the installed version or an existing mirror. Some reference inventories describe optional local files.

This release does not claim end-to-end runtime validation for every host or a general performance benefit from loading the entire catalog.
