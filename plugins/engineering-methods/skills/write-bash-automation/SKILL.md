---
name: write-bash-automation
description: Write or diagnose Bash build, CI and lab wrappers with deliberate quoting, status handling, bounded subprocesses and cleanup of owned resources.
---

> **Wéi zhī yú wèi yǒu, zhì zhī yú wèi luàn** — 为之于未有，治之于未乱

Decide what happens on partial failure before the first write. Check cleanup and exit status.

# Reliable Bash automation

Resolve Bash versus POSIX sh, interpreter version and the maintained caller/environment. Use arrays for argument lists in Bash, quote expansions and preserve argument boundaries. Do not replace structured data with word splitting or eval. Match shell syntax to the script's declared interpreter.

Treat command status, pipeline status and captured output separately. `set -e` has conditional/function/substitution exceptions and is not a complete error policy; `pipefail` changes which pipeline failures surface. An expected failing grep/test must not accidentally abort or hide the real failure. Under `if ! command`, `$?` is the negated status; preserve the original status when reporting it.

Bound waits and retries, test actual readiness rather than only process creation, and own the PIDs/process groups being cleaned up. Save logs to files or drain pipes so verbose children cannot block. Handle success, failure and signals through scoped cleanup without killing unrelated jobs or overwriting the original exit status. Readiness on an already occupied port can identify the wrong process.

Use mktemp/atomic replacement where applicable and preserve known-good outputs until generation succeeds. Sourced scripts share caller state; traps, cwd, options and exported variables are observable contracts. Avoid accidental credential/config output from tracing or command substitution.

Run `bash -n` and available ShellCheck on the changed script; use the owner's shfmt style where selected. Add only meaningful process tests for failure propagation, timeout, partial output or cleanup relevant to the change. The [ShellCheck guide](https://raw.githubusercontent.com/koalaman/shellcheck/master/README.md) supports diagnostics; tool availability does not authorize a repository-wide reformat.
