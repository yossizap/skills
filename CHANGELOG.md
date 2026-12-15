# Release notes

## v0.1.0

First packaged release of Engineering Skills. The [catalog](CATALOG.md) contains 144 skills in 30 bundles. The local installer supports Codex, OpenCode, Oh My Pi and Claude Code. The Claude-specific `spec-to-code-compliance` bundle retains upstream version 2.0.2. OpenCode and Codex also have seven selectable roles.

- [Install locally](README.md#installation-and-host-behavior) and inspect the dry run before resolving conflicts. Global routing is separate and optional.
- [Replay the published evaluations](evaluations/README.md) without a model. Live runners cover routing, editing, engineering cues, source navigation and implementation. The [autonomous comparison](evaluations/navigation/AUTONOMOUS.md) records tool use and hidden checks separately.
- [Review compatibility](docs/compatibility.md) before installing integrations. Skill installation does not provision compilers, external services, Vale, model access or a full documentation mirror.
- [Find upstream documentation](docs/reference-sources.md) using the installed version or an existing mirror. Some reference inventories describe optional local files.

This release does not claim end-to-end runtime validation for every host or a general performance benefit from loading the entire catalog.
