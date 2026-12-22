---
name: verify-software-change
description: Select and run proportionate regression checks for a software change, diagnose test-environment errors, and state exactly what the resulting evidence establishes. Use for verification, test plans, and regression coverage.
---

> **Tīng qí yán ér guān qí xíng** — 听其言而观其行

Compare the claimed behavior with a check that would fail if the claim were false.

# Verify a software change

Use this for executing focused checks against changed behavior. Use `review-software-change` for findings from a diff and `prepare-for-push` for a branch readiness decision.

Identify what the old implementation would do on the new case. When practical, run that check on both versions in isolation. Confirm the old failure is for the intended reason. If the existing suite passes unchanged, demonstrate the requested behavior separately through the actual entry point.

Inspect the changed behavior and the repository's test index/runner. Map each
claim to the smallest existing check that can establish it, then the relevant
maintained gate. Reuse named suites rather than copying their path selections
into another runner. Choose scope by the affected contract and blast radius.

Verify interpreter, imported package location, executable, preset, and fixture
identity before trusting results in a multi-worktree environment. Collection
under the wrong interpreter or imports from another checkout are environment
errors. Preserve them for diagnosis without labeling them product regressions.

Check that the selected test would fail for a plausible broken implementation, not merely execute the new path. Add a regression when behavior or risk warrants one; do not create tests that
only repeat implementation details or assert wording for a trivial edit. For a
reproducible bug, check that the regression exposes the original failure. For
browser interactions, assert both action and resulting state; use accessible
roles and stable identities rather than incidental DOM order. Include the
relevant delayed, failed, disconnected, or stale transition.

For an accelerated lookup, compare returned identities and relationships with an independent native export or direct query. Include an absent key and a changed or deleted record. Check incremental refresh against a clean rebuild and verify how stale answers are surfaced.

Keep proof surfaces separate:

| Evidence | Establishes within the exercised scope |
| --- | --- |
| Unit/contract check | Local semantics, rejection, or serialization |
| Integration/installed-package check | Cross-owner or installed behavior |
| Mock/replay/browser check | The exercised application path |
| Native/target/hardware run | Behavior on that actual runtime or device |
| Fuzz/model check | Exercised inputs or a property under named bounds |
| Retained acceptance record | Only its stated authority and approval scope |

A round trip can share the same bug in both directions. Use an independent
oracle for an independence claim and record shared parsers, inputs, or helpers.
Preserve missing-data and coverage counts alongside accuracy statistics.

Separate passed, failed, skipped, not-run, and unavailable checks. Do not replace
a required missing runtime with a mock or silently widen a tolerance. Record
exact commands and result counts when available, plus material limits. Once
focused checks and the appropriate gate pass, repeat or broaden only to resolve
a new failure, edit, or remaining uncertainty.

For an interactive UI defect, begin with the user's default entry state and exact
input method. Do not silently enable a mode, choose a helper control, or replace
a mouse gesture with an API call. Assert rendered feedback and durable state;
wait for the UI to settle before the next action. Verify relevant occupied and
empty targets and that the gesture did not trigger a neighboring action. Use
isolated fixtures or cleanup when tests mutate shared state.

A repeated user failure report invalidates the prior completion claim until the
mismatch is explained. Compare the tested runtime, served build, layout and mode
with the user's path. State separately whether code was changed, built, hosted,
and exercised on that hosted instance. A single prepared browser path supports
only that path; screenshots and alternate controls do not prove the gesture.

## Published examples and artifacts

Run the published command outside the checkout against the installed build. Reopen output with an independent reader. Pin fixture origin, redistribution rights, version, digest and how expected values were obtained. Test invalid input, interrupted publication, prior output and rerun. For large files state byte budget and offsets at head, interior and tail. Sampling cannot prove completeness. Report missing required cases even when every collected test passed.
