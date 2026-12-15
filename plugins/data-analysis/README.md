# Data Analysis

Engineering statistics and evidence-aware analysis review.

## When to use

Collected measurements need inference or an existing numerical conclusion needs checking.

## Skills

| Skill | Use for |
|---|---|
| [design-numerical-experiment](skills/design-numerical-experiment/SKILL.md) | Design a reproducible correctness experiment for a DSP or numerical implementation, including an independent oracle, error bounds, and boundary cases. |
| [statistical-analysis](skills/statistical-analysis/SKILL.md) | Analyze engineering measurements with suitable estimates, uncertainty and tests that account for repeats, correlation and experiment design. |
| [validate-data](skills/validate-data/SKILL.md) | Review a numerical analysis or presentation for data lineage, aggregation errors, uncertainty and conclusions unsupported by the measured scope. |

## Usage

Example task: “Check whether the reported difference is supported by the actual independent runs.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Preserve source/units, independent-run structure and uncertainty. A supplied-data review does not start a new benchmark campaign.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
