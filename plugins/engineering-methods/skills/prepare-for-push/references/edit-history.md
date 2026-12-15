# Edit a commit series

Use this for a requested rewrite. A readiness check can recommend edits without changing history. Clarify whether “squash” means cleaning up local commits or selecting squash-on-merge at the forge. The latter usually needs no local rewrite.

## Establish the range

Inspect the current branch, upstream, worktree and target. Confirm a clean worktree, no operation in progress and an unambiguous base. Preserve unrelated work. For a linear topic branch, inspect the following before editing. Set `target` to the verified target ref.

```sh
base=$(git merge-base "$target" HEAD)
git log --reverse --format='%h %an %s' "$base"..HEAD
git log --merges --oneline "$base"..HEAD
```

Check whether others depend on these commits. Stop before rewriting shared history without agreement. Rewriting changes IDs and can invalidate signatures, approvals and CI evidence. A linear rebase can flatten merges. For a merge-bearing range, inspect topology and choose an explicit merge-preserving plan or avoid the rewrite.

## Choose the smallest edit

For either operation, record the old tip and create a unique local recovery branch before editing. Keep it until verification is complete.

```sh
old=$(git rev-parse HEAD)
git branch "backup/series-$old" "$old"
```

For an isolated message change at the tip, check that the index is empty and use `git commit --amend --only`. For a series, use `git rebase -i --autosquash "$base"`.

Run each step only after the previous one succeeds. Review the todo before saving. Use `reword` for a message, `fixup` for a correction whose message can disappear, and `squash` to combine changes while editing the explanation. Preserve necessary authorship, trailers and issue references. Keep independently reviewable or revertible changes separate. For example, fold a typo correction into its parent and keep an unrelated behavior fix separate.

On conflict inspect the intended patch and staged resolution before continuing. Abort an active rebase with `git rebase --abort` if the intended result is unclear. For a completed rewrite, recover from the saved ref on a separate branch before considering any destructive reset.

## Verify and publish separately

For a message-only or squash-only rewrite on the same base, require identical final trees. Compare the old and new series and inspect any unmatched patches. Squashes can change patch pairing even when the final tree matches.

```sh
git diff --exit-code "$old" HEAD --
git range-diff "$base..$old" "$base..HEAD"
git log --reverse --format=full "$base"..HEAD
git status --short
```

Rerun relevant checks if content or intermediate buildability matters. Report the old and new tips and the recovery ref. Leave the remote untouched unless publishing the rewritten series was requested. For an authorized update to a published topic branch, use an explicit lease tied to the reviewed old remote tip. Stop on a mismatch and inspect incoming work. Never refresh the lease merely to get past a rejection.
