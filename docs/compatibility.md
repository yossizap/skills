# Compatibility and skill conflicts

## Instructions versus integrations

Codex, OpenCode, OMP and Claude read directory skills. The installer creates one direct child directory link per skill, not a nested category tree. No native extension API is assumed. Compiler, solver, application, MCP and provider setup remains separate.

Native profiles are available for both OpenCode and Codex through `--profiles`. Codex uses seven standalone agent TOMLs and seven primary role profiles plus a reversing-session preset; see [Codex personalities](../profiles/codex/README.md). Model/provider settings remain inherited. Spawned Codex roles inherit the parent's permissions; they do not enforce OpenCode allowlists. Claude/OMP can reuse the role prose but do not yet have native personality adapters in this collection.

REA and GhidraMCP register over standard local MCP for all four hosts through the [integration setup](../integrations/reversing/README.md). Native client commands are used where available. REA provides headless Ghidra access; direct GhidraMCP connects to the selected interactive Ghidra project or can run against an explicit headless target.

## Precedence

- OpenCode V2: later registered sources win by skill ID. Explicit `skills` entries follow automatic sources and later array entries win. Project paths outrank global defaults. V1 behavior may differ; inspect the installed release.
- OMP current main: authored native `.omp` skills outrank ordinary plugin/provider copies; explicit custom directories outrank providers. Differing same-name variants retain namespaced access, while identical realpaths/content collapse. Native user destination is `~/.omp/agent/skills`. OMP profiles can have another agent directory.
- Claude: scope and plugin namespaces affect resolution. Installing a directory skill does not remove plugin versions or managed skills.
- Codex: standalone and marketplace/plugin skills can coexist; do not modify bundled system skills or plugin caches to resolve a name conflict. Select one installation route for a given collection.

Installer `--conflict` handles filesystem collisions at its own destination. It does not claim to resolve every project, managed, builtin or custom-path conflict. The inspection helper enumerates ordinary authored paths; the running host registry establishes which source won.

## Choosing variants

Keep a specialized local workflow when its project/bench integration matters; use the generalized collection for portable work. A matching name alone is not a reason to delete a personal skill. The inspection helper reports the source paths so the choice is reviewable.

## Upstream references

- [OpenCode skills, discovery and precedence](https://opencode.ai/docs/skills/)
- [OMP skill discovery and collisions](https://github.com/can1357/oh-my-pi/blob/main/docs/skills.md)
- [Claude skill scope and collisions](https://code.claude.com/docs/en/skills)
- [Codex skill authoring](https://learn.chatgpt.com/docs/build-skills)
- [Trail of Bits installation and marketplace structure](https://github.com/trailofbits/skills)

Packaging and isolated filesystem installation are tested locally. A fresh-checkout bootstrap installed all four destinations, and isolated Codex native marketplace import plus plugin installation passed. The current OpenCode registry is exercised separately. OMP and Claude executable discovery have not been exercised on this machine; documentation/source compatibility is not an end-to-end runtime result.
