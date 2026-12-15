# Validate a GitLab pipeline change

Start with the owning project, pipeline source, ref, server version and expected job set. Inspect the current include tree, shared defaults and hidden jobs before introducing a template. Preserve local naming and reuse conventions. Check the expanded configuration because inherited arrays such as scripts or rules can be replaced wholesale.

Write a small expected matrix for affected cases. For example, a documentation-only MR should omit the native build, a source MR should build and test, and only a release tag should expose publication. Evaluate `workflow:rules` before job rules, then the first matching rule for each job. Include the no-match case. Check whether the chosen source has a diff base for `changes`.

From the correct project, check the installed CLI and use the configured GitLab server for lint and simulation. These commands send configuration to GitLab. Without access, record a local review only.

```sh
glab ci lint --help
glab ci lint .gitlab-ci.yml
glab ci lint --dry-run --include-jobs --ref "$EXISTING_REF" .gitlab-ci.yml
```

Check which included files the server resolved. Local edits to other included files may be absent on the remote ref. A branch simulation cannot establish MR, schedule or parent-pipeline behavior. Use existing pipeline evidence for those sources or mark them unverified. Never trigger a release to validate the graph.

Compare actual jobs with the matrix. Trace each required `needs` edge to an included producer and verify expected artifact paths and expiry. For a conditional producer, align rules with its consumer. Use an optional edge only if the consumer can run without the output. Report the first differing rule, missing edge or artifact, and the ref and source actually tested. Runner availability and successful execution require separate evidence.
