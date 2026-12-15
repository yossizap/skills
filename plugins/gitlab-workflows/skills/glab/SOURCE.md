# Source and adaptations

- Source: https://gitlab.com/gitlab-org/cli (revision `v1.138.0`).

Adapted for this collection: packaging, a pinyin-first engineering cue, and any workflow changes recorded in `IMPORT.json`. Upstream license and notices remain applicable. These adaptations are independent of the upstream authors and imply no endorsement.

Collection routing review: narrowed discovery descriptions and proportional workflow scope. Where applicable, detailed methods moved to on-demand references, unavailable companion-skill requirements were removed, and repeated approval/process requirements were reduced. The specific changes are recorded in Git.

MR review reference adapts the inline-location and prior-thread deduplication ideas from [OpenDataHub code-review-skills](https://github.com/opendatahub-io/code-review-skills/blob/main/skills/gitlab-code-review/SKILL.md). The wording and local-draft default are collection-specific; no upstream posting script is bundled.

The validation procedure adapts repository convention discovery and graph verification from [GitLab's CI skill](https://about.gitlab.com/resources/well-architected/cookbook/skills/gitlab-ci-skill/) using the existing [glab ci lint](https://docs.gitlab.com/cli/ci/lint/) interface. No upstream helper installation is required.
