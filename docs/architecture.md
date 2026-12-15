# How the collection works

A host discovers installed skills. The user or assistant selects a workflow, reads its instructions and uses the tools available in that environment. The collection has no central dispatcher. Host permissions and tool availability determine what can run.

## From request to evidence

1. **Choose a role.** A [personality](../profiles/current/README.md) sets responsibilities. The planner can delegate research, the orchestrator reviews delegated work and the builder owns implementation through verification. A user can also select a reviewer directly. Skills work without a profile.
2. **Route by the requested result.** The optional [routing block](../profiles/shared/routing.md) distinguishes adjacent tasks. Start with one skill. Add another when the task exposes a separate need. The host may include skill descriptions in context before any skill loads.
3. **Read the procedure.** Each bundle groups related skill directories under `plugins/<bundle>/skills/`. The [catalog](../CATALOG.md) links to each entry point. Keep the core procedure in `SKILL.md` and open references or scripts when the relevant step calls for them. The [Chinese cues](design-philosophy.md) reinforce decisions without adding required steps.
4. **Check the result.** For a failing DSP implementation, the builder can use bit-exact verification to locate the first differing cycle. After changing the responsible operation, rerun the failing input and the surrounding cases. A plausible explanation alone leaves the failure unresolved.

## Maintaining the package

Keep each procedure with its supporting files. Record upstream provenance and adaptations in `SOURCE.md`. Follow the [authoring workflow](../plugins/knowledge-retention/skills/create-agent-skill/SKILL.md) for a new procedure and check [overlapping routes](routing.md) before adding a new entry. Edit the OpenCode agent sources under `profiles/current/agents/` and run `python3 scripts/sync-codex-profiles.py` to regenerate their Codex counterparts.

The installer links skill directories so local updates reach the hosts. Profile and routing installation are separate options. [Compatibility](compatibility.md) describes host differences. Large documentation trees, provider credentials and machine-specific tools stay outside the package.

## What the tests establish

[Routing trials](../evaluations/routing/README.md) measure selection. [Autonomous trials](../evaluations/navigation/AUTONOMOUS.md) supply the selected skill and measure task outcomes. A correct route can still lead to a faulty implementation. Supplying a skill also bypasses discovery, so those trials cannot measure whether a host would choose it. See the [evaluation index](../evaluations/README.md) for replay commands and limitations.
