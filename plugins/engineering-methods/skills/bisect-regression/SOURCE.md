# Source and adaptations

Original general-purpose workflow for source-regression bisection. Adapted the endpoint confirmation, benchmark classification, build-at-each-revision, and final diff inspection concepts from [ROCm/FlyDSL's bisect-perf-regression skill](https://github.com/ROCm/FlyDSL/blob/main/.claude/skills/bisect-perf-regression/SKILL.md), without copying its text or GPU-specific commands. The [official Git bisect documentation](https://git-scm.com/docs/git-bisect) supports the command sequence and `git bisect run` exit-code behavior. No upstream code or assets are imported.
