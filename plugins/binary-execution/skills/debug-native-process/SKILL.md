---
name: debug-native-process
description: Reproduce and diagnose native crashes or hangs with matching binaries, libraries, core files and scoped GDB/LLDB or record/replay evidence.
---

> **Jiàn wēi zhī zhù** — 见微知著

Match the executable and symbols to the observed failure before trusting a source line.

# Native crash and hang diagnosis

When source and matching symbols explain the symptom, stay with the source debugger. Escalate to binary reconstruction only for a specific missing implementation detail or an explicit artifact-analysis task.

This workflow owns native debugger/core/replay operations. For QEMU guest, device or TCG behavior start with qemu-debug. Use systematic-debugging only when an unexplained failure needs additional hypothesis/reproduction structure; a known cause and focused debugger check do not require restarting a general investigation.


Preserve the failing input, executable/build ID, libraries, arguments, environment, working directory and relevant thread/process state. Match debug information to the actual loaded image before interpreting symbols. A debug rebuild can change optimization/timing; retain the production observation and state what the reproduction changes.

Choose a bounded live launch, an existing core or the maintained replay workflow. For GDB, `gdb -q PROGRAM CORE` and batch commands such as `thread apply all bt`/`info sharedlibrary` can inspect a matching core without running the program. LLDB has a different command set; use its selected version's help. A core is a snapshot and may omit pages/register/context needed for the question.

For a hang, distinguish blocked I/O, lock contention, livelock and active computation with thread stacks and relevant system/trace evidence. Attaching or evaluating expressions can stop or alter a process; stay within the requested target/session. An optimized-out variable is not evidence of corruption. Use DWARF inspection for metadata disputes.

Use a minimal reproducer, targeted breakpoint/watchpoint or available sanitizer when it discriminates the hypothesis. For rr or another record/replay tool, check supported platform/CPU/kernel and workload behavior; external devices and timing effects may not replay faithfully. A race disappearing under observation needs evidence rather than a forced conclusion.

See [GDB files](https://sourceware.org/gdb/current/onlinedocs/gdb.html/Files.html) and [core snapshots](https://sourceware.org/gdb/current/onlinedocs/gdb.html/Core-File-Generation.html). Record the faulting operation/thread, implicated lifetime/state and a concrete regression or replay result. Imported debugger guidance is not a claim that a binary or hardware target was exercised.
