# Focused change-impact review

Identify the selected base/head and scope before following history. Read removed behavior in its original context and compare the reason for the change with what callers rely on. git show and narrow git log -S/-G queries can answer that without switching a dirty checkout.

Trace only consequences that can change the verdict: public API/ABI, serialized values, persisted state, task cancellation, error handling or a caller whose precondition changed. For a backport, check dependency commits and the destination branch's actual invariants rather than assuming the same patch has the same effect.

Choose a reproducer or existing contract test that distinguishes baseline from candidate. Do not infer coverage from the existence of a test file or raise severity solely because a test is missing. Report concrete trigger/consequence/location, supporting checks and material unexamined scope. A report file, whole-repository baseline audit and automatic high-risk label are unnecessary for an ordinary scoped review.
