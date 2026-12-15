# GitLab merge request review, with a local draft

Use this branch for an MR review when the request needs inline locations or comparison with earlier threads. First establish the GitLab instance, project, MR IID, and exact diff version. Use the MR version’s `diff_refs.base_sha` and `diff_refs.head_sha`. Check the source and target projects for fork MRs. A merged-results pipeline may run a synthetic merge commit. Verify the SHA before relying on CI evidence. In a local checkout verify the MR target branch and merge base; do not assume `origin/main`. Review the committed MR range, not unrelated uncommitted files. Use repository guidance and `review-software-change` for the technical review.

These examples are read-only. Replace `group/project`, `42`, and the ref names with verified identities. Check installed `glab ... --help` for version-specific flags:

```sh
glab mr view 42 -R group/project --output json
glab mr diff 42 -R group/project --raw
glab mr note list 42 -R group/project -F json
# For a local checkout after verifying the target branch:
# Set base and head from the verified MR version. Both commits must exist locally.
git diff --unified=0 "${base:?}" "${head:?}" -- path/to/file
```

For additions and modifications choose a changed line on the new side. Use a repository-relative path and confirm it against the exact MR diff. A removed-line finding needs an old-side location. Explain the trigger and consequence in the comment so it stands alone. If the defect spans several lines, choose the first changed line that makes the cause visible. An existing test name, a prior comment line, or a line in the working tree is not a substitute for verifying the current diff position.

Before drafting, compare each finding with existing MR discussions. Treat a resolved or answered thread as prior evidence, not an automatic veto: if the current code still has the same defect, explain what changed or why the answer no longer holds. Group repeated manifestations of one root cause into one representative comment and refer to affected paths in that comment. Do not emit near-duplicate comments on adjacent lines or merely restate a prior suggestion. Zero inline comments is valid when no concrete defect remains.

Draft in the response by default. If asked for a file, include a summary, MR version, path, side, line, severity, trigger, consequence and proposed wording. Check all discussion pages and replies. If the CLI omits threads, use `glab api --paginate "projects/${project_id:?}/merge_requests/${iid:?}/discussions"` on the verified host. Recheck the MR head before posting and recompute positions after any update. A local file is not a GitLab pending draft note. `glab mr note draft create`, `glab mr note create`, and `glab api -X POST` write to GitLab; run them only when the user has authorized that write. If authorized, `glab mr note create 42 -R group/project --file path/to/file --line 42 -m "<verified finding>"` posts a new-side inline comment; `--old-line` is for a removed line. Use `--reply <discussion-id>` for an authorized reply rather than creating another thread. Recheck `glab mr note create --help` before posting because its flags can vary by version.
