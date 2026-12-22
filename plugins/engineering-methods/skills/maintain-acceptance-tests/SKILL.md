---
name: maintain-acceptance-tests
description: Create or revise factory acceptance test (FAT) procedures, requirements traceability and qualification matrices, or evidence reports across runs and retests. Not filesystem work, routine regression selection or bench operation.
---

> **Tīng qí yán ér guān qí xíng** — 听其言而观其行

Compare the claimed behavior with a check that would fail if the claim were false.

# Maintain acceptance tests

Identify the requested deliverable first. A procedure says what to do. A qualification matrix says which configurations have evidence. An acceptance report records a particular event. None grants sign-off. Use the local template, contract and designated reviewer. If absent, label the output a draft and list unresolved decisions.

## Freeze the procedure

Record requirement source, revision, applicability, stable ID, responsible party and witness. Distinguish factory, integration and site conditions. Map requirements to zero or more case IDs before collecting tests. Flag uncovered requirements, orphan cases and unsupported configurations. Test collection can populate a catalog, never approve a threshold.

For each case specify setup, build, equipment identity and calibration validity, safe limits, stimulus, settling, observation window, independent reference, units, comparison including equality, uncertainty rule, retained artifacts and restoration. Resolve missing decision rules before judging borderline measurements. Follow the lab owner for physical execution.

## Reconcile evidence

Start from the required matrix, not the successful runs. Attach immutable attempt IDs, timestamps, effective configuration, environment and raw artifact digests. Distinguish missing, interrupted, invalid and out-of-limit measurements. Check units, completeness and delivery before comparison. Show unexpected and duplicate receipts. Keep report generation status independent of measured outcomes.

On revision, diff applicability, methods, limits and configuration. Preserve old reports and link superseding attempts to the original discrepancy. Do not transfer evidence across scopes without documented equivalence. Record waiver authority, rationale, scope and expiry separately from observations. Leave unresolved failures visible even after a passing retest. Return open actions and who can close them.

## Offline exercise

Run `python3 acceptance.py example.json` in this skill directory. The [fixture](example.json) uses one minimum count per case and exact revision/build/profile matching. The [renderer](acceptance.py) prints a procedure, attempt report and qualification evidence matrix. Exit 0 means all scoped counts met their limits, 1 means review, 2 means invalid input. None means acceptance. Change the revision without adding receipts: every required case should be missing. For a real job replace the synthetic policy with the approved one; this exercise does not verify raw artifacts.
