---
name: review-software-change
description: Review a diff, commit, patch, or pull request for concrete defects, regressions, contract breaks, missing evidence, and unsupported claims. Use for code review and audit; a review request alone does not request implementation changes.
---

> **Bù yǐ rén fèi yán** — 不以人废言

Test the strongest objection against the diff, a reachable caller and an observable consequence, whoever raised it.

# Review a software change

For a changed interface, trace a representative affected caller and its test. Use a matching reference index to find candidates across packages. Check generated bindings, configuration and dynamic dispatch where relevant before concluding there are no consumers. Cite the source lines that establish impact.

Inspect the requested diff and nearby ownership guidance first. When present,
use `docs/review.md` or follow the relevant links in `docs/review/README.md`
for the affected paths. Require a current trigger and consequence even if
earlier reviews flagged the same pattern. Only derive new guidelines from
history on an explicit request. For GitLab discussion context or inline draft
locations, use `glab` when available.

Identify changed contracts and trace each affected input through implementation, callers,
serialization, and focused tests. Inspect dependency pins, effective patches,
and generated owners when those boundaries changed.

For a change whose impact is unclear, inspect the relevant baseline with git show/diff
and scoped history without disturbing the working checkout. Trace removed validation,
changed defaults and public behavior through actual callers, serialized/persisted formats
and deployment configuration. A caller count helps choose search scope but does not
establish impact by itself. Check whether modified failure paths are exercised; missing
coverage is a limit, not automatically a defect or elevated severity. Use
[change-impact notes](references/change-impact.md) when backports, deleted behavior or
transitive consumers make that work necessary. For documentation or review-guidance changes, use
[scoped guidance](references/scoped-guidance.md) to check authority, reader paths,
and the status of earlier suggestions.

Look for a concrete trigger and observable consequence. Check relevant failure
paths, empty/missing values, stale state, cancellation, resource bounds,
round trips, units/time boundaries, and compatibility. Distinguish deliberate
behavior changes from accidental regressions using the actual request and
current contract.

Use narrow checks or a minimal reproducer to resolve material uncertainty.
A passing check does not disprove an unexercised failure. A test or validator
existing in the tree does not establish that it ran. Read the relevant diff
before citing a historical change as precedent.

For result and documentation claims, trace requested values to effective state
and actual evidence. Partial fulfillment remains partial even if permitted by
an option or a successful tool response. Check that generated documents were
changed through their owner and that a mock, bounded proof, or modeled cycle
count has not become a stronger claim.

Report supported findings first, ordered by impact, with an exact path/location,
trigger, consequence, and concise reason. Separate unresolved questions and
checks run. If no defects are established, say so with the material untested
scope. Avoid speculative findings and cosmetic requests that do not change
correctness or maintainability. Implement fixes only when that work is requested.

For interaction changes, trace who owns pointer down, movement, release, cancel
and double-click across framework and custom handlers. Seek a default-state
counterexample, an occupied-target case, and an unintended neighboring action.
Check that tests use the user's input method and observable outcome rather than
only an API action or alternate form. Treat overlapping gesture owners and
silent mode gates as concrete investigation targets, not automatic findings.
