---
name: prepare-for-push
description: Write or review concise commit messages, reword or squash a requested Git series, or check branch readiness before push. Publishing is separate.
---

> **Mǐn yú shì ér shèn yú yán** — 敏于事而慎于言

Check the outgoing diff and describe only what it changes.

# Prepare for push

## Commit messages

For a message alone, inspect the staged diff or named commit and the repository's conventions, then stop after drafting. For a requested rewrite follow [edit a commit series](references/edit-history.md). Run the full readiness review only when relevant.

Use one concrete subject per logical change. Follow local prefixes and required trailers. Otherwise lead with a verb and aim for about 50 characters when clear. Read it in `git log --oneline`. Prefer “Keep the last sample across block boundaries” to “Implement comprehensive improvements to stream processing”.

Omit the body when the subject suffices. Add a short explanation for a surprising cause, constraint, compatibility impact or trade-off. Keep required issue links, attribution and test evidence. Drop file inventories, chat summaries, generic claims of quality and routine test transcripts. Never invent rationale or results.

For a draft message file, the optional `maintain-technical-docs` helper accepts `--kind commit`. Treat its suggestions as a second read. Check verbs against the actual diff. If the reason for a change is unknown, leave it out.

Inspect the actual outgoing subjects, bodies, authors and trailers. Replace phase numbers and review narration with the behavior changed. Omit unsolicited assistant credits in new messages. Preserve required attribution and real contributors. Correct generated trailers before publication within the authorized history scope.

For public releases inspect tracked files, reachable history and shipped artifacts for home paths, user identities, internal hosts, private package sources and embedded build directories. Include exports, presets, debug metadata and generated documentation. Verify a fresh clone without local overrides. See [Trail of Bits open-sourcing](https://github.com/trailofbits/skills/tree/main/plugins/open-sourcing) for the broader publication review.

## Establish the change

Identify the local branch, intended push destination and MR target separately. For example, a feature branch may push to `origin/feature` while the MR targets `upstream/main`. Check `git status --short`, `git log origin/feature..HEAD` for newly reachable commits and `git diff upstream/main...HEAD` for the MR change. Substitute the actual refs. Check for divergence or stale remote-tracking refs and state when remote state is unknown. For a new branch, skip the nonexistent destination comparison and use the intended integration base for review.

Review staged, unstaged, and relevant untracked files separately because dirty worktree edits are not in outgoing `HEAD`. If no integration base is available, state the assumed comparison base or ask only when that choice materially changes scope. Do not describe a clean working tree as proof that the outgoing commits are sound. Keep unrelated local edits out of the report and do not alter them.

## Review and verify

Use `review-software-change` to seek concrete defects in the actual outgoing diff and any relevant uncommitted changes. Use `verify-software-change` to select focused tests from the affected contracts and the repository's maintained checks. Run applicable deterministic checks with the repository's declared interpreter and dependencies. On a check-only request, report findings without editing. When fixes are authorized, resolve failures within scope and rerun only checks affected by the fix. A manual advisory agent review can add another perspective, but its opinion does not replace executable checks or a supported finding.

When local edits affect a check, verify the committed revision in an isolated checkout or explicitly limit the result to the working tree. Treat missing dependencies, unavailable target hardware, and skipped checks as explicit limits. Record exact commands, outcomes, and the revision or working-tree state they exercised. Check for accidental files, secrets, generated output, and diff whitespace using the repository's own practices, without claiming an automated scan is exhaustive.

For changed authored Markdown, optionally run the offline Vale check from `maintain-technical-docs` if that skill is installed. Inspect only the outgoing lines. Keep editorial suggestions separate from readiness findings. Skip unavailable tooling and avoid a second lint pass if the same revision was already checked.

## Optional local hook

If the repository already has pre-commit and a maintained deterministic check, [the local pre-push example](references/pre-commit-template.md) can make that check easy to rerun. Adapt the command to the owning repository and exercise it directly before offering the configuration. Do not add or install a hook merely because this skill was invoked. The hook is a convenience for local feedback, not proof that the reviewed Git range or a manual review passed.

## Report readiness

State the comparison base, outgoing commits and working-tree scope, findings or fixes, checks passed/failed/not run, and material limits. Say whether the change is ready for the user's next action under those limits. Do not install tools, create hooks, commit, or push unless the user requested those actions.
