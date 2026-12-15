# Portable skill starter

Adapt this starter to the destination repository. Remove sections the workflow does not need.

```text
<skill-name>/
  SKILL.md
  SOURCE.md
  references/       # only conditional detail needed by the task
  scripts/          # only repeated, deterministic operations
  assets/           # only files copied into the output
```

```markdown
---
name: <short-action-name>
description: <Capability and realistic trigger; distinguish adjacent work.>
---

> **<Pinyin>** — <Hanzi>
> <Plain English engineering cue.>

# <Task title>

State the result and the key decision that changes how the work is done.

## Work

Give the smallest usable procedure, including necessary scope and evidence limits.
Link conditional details only where needed.

## Verify

Name an observable check and what it does not establish when that boundary matters.
```

Choose a pinyin, Hanzi, and English cue that fits the procedure and keep it brief. In this collection place the cue immediately after frontmatter. In `SOURCE.md`, name original work, identify adaptations, and link upstream material used. For imported material retain its license and notice. Prefer a supported example over a broad checklist.

## Register in this collection

1. Add the canonical folder to an existing topic under `plugins/<bundle>/skills/`. Check the bundle README and `docs/routing.md` for competing triggers.
2. Register the name, bundle, path and origin in `skills-manifest.json`. Link `skills/<name>` to the canonical folder with a relative symlink.
3. Update the bundle README, `CATALOG.md`, root README counts and any affected routing entries. A new bundle also needs plugin metadata and a marketplace entry.
4. Run `python3 scripts/validate-skills.py` and `python3 -m unittest discover -s tests`. Preview host destinations with `python3 scripts/install.py --host all --skill <name> --dry-run` after replacing the placeholder. Check actual host discovery separately.
