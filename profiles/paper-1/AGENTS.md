# Repository guidance

Use the repository's existing commands, conventions, and architecture before inventing new ones.

Verify changed behavior with the narrowest relevant checks, then broader checks when risk warrants them. Never report a check as passed unless it was actually run and its result observed.

Preserve user changes. Do not delete unknown files, rewrite unrelated work, force-reset branches, push, publish, or deploy unless explicitly authorized.

For work that spans several phases, several agents, or likely context resets, load the `campaign-work` skill. Do not create process artifacts for small tasks.

When an independent reviewer is warranted, review both the implementation and the assumptions that led to it.
