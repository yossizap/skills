---
name: gh-address-comments
description: Resolve GitHub PR review threads with gh and implement the requested comment scope while preserving review context and concrete verification.
---

> **Wēn gù ér zhī xīn** — 温故而知新

Read the original concern against the current diff before editing.

# Address GitHub review comments

Identify the intended repository/host, PR and revision. Use `scripts/fetch_comments.py` from the selected branch to retrieve conversation comments, reviews and inline threads, or use gh's maintained commands for an explicitly selected PR. The helper assumes the current branch PR; confirm that identity before using its output.

Separate unresolved actionable requests from stale/outdated threads, questions and already handled items. Follow the user's selected scope; when they requested all actionable comments, proceed with that scope instead of asking for a second selection. Resolve contradictory requirements before dependent edits while continuing independent fixes.

Trace the cited code and contract, apply relevant fixes and run proportionate checks. A reviewer suggestion is evidence to assess rather than a reason for cosmetic churn or a contract regression. Report addressed items and any concrete disagreement or missing information with supporting locations.

Posting replies, marking threads resolved, pushing and changing review state are separate service actions that follow the user's existing authorization. No generic escalation instruction is imposed by this skill. gh authentication and access to the selected host remain prerequisites.
