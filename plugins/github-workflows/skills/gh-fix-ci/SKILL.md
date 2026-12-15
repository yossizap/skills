---
name: gh-fix-ci
description: Diagnose and fix requested GitHub Actions failures with gh, matching the PR commit, failing jobs and focused regression checks.
---

> **Tīng qí yán ér guān qí xíng** — 听其言而观其行

Trace the failing job to the command and output that explain the failure.

# Diagnose GitHub Actions failures

Resolve the repository/host, selected PR or commit and available gh authentication. Use already authorized access and the actual host's permissions. Missing credentials or inaccessible logs are an information gap, not an instruction to repeatedly elevate or change accounts.

Use `scripts/inspect_pr_checks.py --repo REPO --pr PR --json` to inspect check state and fetch relevant GitHub Actions logs. Its --help describes limits. Match run/head SHA and attempt, distinguish failed/cancelled/timed-out/pending jobs, and retain the failing step plus useful surrounding diagnostics. External CI providers need their own maintained client rather than invented GitHub log support.

Trace the failure into the current workflow, build inputs and source. Separate configuration, missing dependency/cache, test regression and infrastructure failure. Fix the requested cause within the existing task authorization; a separate approval round is unnecessary when a fix was already requested. Reproduce with the smallest matching local check when possible, then inspect the new CI attempt if one was requested/run. Existing logs do not establish that the changed commit passed.

Return cause, changed behavior, checks and remaining CI state. Reading or fixing code does not itself post comments, push or rerun remote jobs unless those actions are authorized. The helper is read-only; GitHub connectivity and gh are prerequisites.
