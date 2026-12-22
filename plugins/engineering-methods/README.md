# Engineering Methods

Project navigation, design, contracts, review, verification, language tooling and focused debugging.

## When to use

Use these skills for project navigation, change planning, review, verification or debugging when the task has no more specific domain workflow.

## Skills

| Skill | Use for |
|---|---|
| [optimize-build-time](skills/optimize-build-time/SKILL.md) | Diagnose and reduce slow software builds or rebuilds while preserving output correctness and dependency behavior. |
| [diagnose-flaky-tests](skills/diagnose-flaky-tests/SKILL.md) | Reproduce and diagnose tests that intermittently pass and fail under apparently identical source revisions. |
| [bisect-regression](skills/bisect-regression/SKILL.md) | Locate the change that introduced a reproducible functional or performance regression across source revisions. |
| [prepare-for-push](skills/prepare-for-push/SKILL.md) | Check outgoing commits, run focused repository checks and summarize push readiness. |
| [organize-agent-ready-repository](skills/organize-agent-ready-repository/SKILL.md) | Organize durable repository entry points, contracts, scoped guidance, examples, and verification paths. |
| [plan-software-change](skills/plan-software-change/SKILL.md) | Design an executable software change from owner, contracts, compatibility, and acceptance evidence. |
| [estimate-resource-budget](skills/estimate-resource-budget/SKILL.md) | Size compute, memory, bandwidth, timing, or capacity from workload dimensions and measured constraints. |
| [property-based-testing](skills/property-based-testing/SKILL.md) | Writes, reviews, and debugs property-based tests — Hypothesis, fast-check, proptest, jqwik, rapid, and Echidna or Medusa for Solidity invariants. |
| [systematic-debugging](skills/systematic-debugging/SKILL.md) | Investigate an unexplained failure through reproduction, boundary evidence and discriminating hypotheses when a tool-specific guide alone does not resolve the cause. |
| [design-product-workflow](skills/design-product-workflow/SKILL.md) | Define product scope, interaction flows, screen content, or delivery slices around a user's real task and verified capabilities. |
| [evolve-software-contracts](skills/evolve-software-contracts/SKILL.md) | Change public APIs, persisted schemas, package boundaries, streaming lifecycles, or dependency integration while keeping producers, consumers, compatibility, and installed behavior aligned. |
| [navigate-project](skills/navigate-project/SKILL.md) | Map an unfamiliar repository or workspace to its maintained owners, agent guidance, task skills, executable contracts, and verification entry points. |
| [build-project-index](skills/build-project-index/SKILL.md) | Build and refresh local source and symbol indexes for repeated cross-file navigation, with freshness and relationship checks. |
| [review-software-change](skills/review-software-change/SKILL.md) | Review a diff, commit, patch, or pull request for concrete defects, regressions, contract breaks, missing evidence, and unsupported claims. |
| [verify-software-change](skills/verify-software-change/SKILL.md) | Select and run proportionate regression checks for a software change, diagnose test-environment errors, and state exactly what the resulting evidence establishes. |
| [maintain-acceptance-tests](skills/maintain-acceptance-tests/SKILL.md) | Maintain acceptance procedures, qualification matrices and evidence reports. |
| [author-api-examples](skills/author-api-examples/SKILL.md) | Teach public APIs with tested examples and recovery. |
| [run-reproducible-benchmark](skills/run-reproducible-benchmark/SKILL.md) | Design, run, review, or optimize a reproducible software or embedded workload benchmark, including correctness, matched A/B comparisons, agent evaluations, end-to-end cost, tails, energy, and honest target claims. |
| [modern-cpp](skills/modern-cpp/SKILL.md) | Choose C++ ownership, lifetime and interface idioms when designing or deliberately modernizing code within its supported standard and ABI. |
| [modern-python](skills/modern-python/SKILL.md) | Configure Python packaging, linting, type checks and standalone-script dependencies while preserving the project runtime and existing tools. |
| [variant-analysis](skills/variant-analysis/SKILL.md) | Find other instances of a known logic, parser, lifetime or concurrency bug by calibrating and gradually generalizing a root-cause search. |
| [mutation-testing](skills/mutation-testing/SKILL.md) | Plan or analyze a targeted mutation-testing campaign to distinguish meaningful assertion gaps, equivalent mutants and incomplete executions. |
| [diagnose-cmake-linking](skills/diagnose-cmake-linking/SKILL.md) | Diagnose CMake configuration, cross-compilation, linking, ABI and installed-library selection using the actual build and loader evidence. |
| [write-bash-automation](skills/write-bash-automation/SKILL.md) | Write or diagnose Bash build, CI and lab wrappers with deliberate quoting, status handling, bounded subprocesses and cleanup of owned resources. |

## Usage

Example task: “Review the changed contract and run the smallest regression that exercises it.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Load only the matching workflow and follow the owning repository commands. Preserve language/ABI/tooling constraints and proportionate verification.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
