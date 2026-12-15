---
name: define-host-fpga-transactions
description: Define or debug host/FPGA command contracts across staging, commit, FIFO acceptance, execution, replies, retries and reset.
---

> **Míng bù zhèng, zé yán bù shùn** — 名不正，则言不顺

Agree on what each side means by a completed operation.

# Host/FPGA transaction contracts

Locate the real producer, staging registers, commit event, FIFO, application consumer and result/readback path. Identify each clock/reset owner and serialization boundary. If the application RTL is missing, deliver an explicit interface proposal and missing evidence rather than inventing its wiring.

Define the observable milestones: host submission, transport receipt, complete staging, enqueue acceptance, consumption, execution completion and result availability. Specify which one an acknowledgement guarantees. A ready-before-issue check cannot establish done-after-issue.

Treat repeated identical writes as distinct events where required. Generate commit events from the actual accepted transaction rather than from address/data changes. For ready/valid interfaces, hold the complete request stable until the defined acceptance edge. Specify payload lifetime, capacity/full behavior, ordering, reset cancellation and how rejection or an unknown outcome is reported.

Serialize the complete staged operation when several host callers could interleave it. Use a held request/accept handshake and an appropriate coherent crossing for multi-bit commands. Define an atomic snapshot or versioned retry protocol for split readback. Keep command backpressure from accidentally blocking unrelated streaming or teardown, with a bounded response to a permanently stalled consumer.

For retries, specify idempotency, transaction identity, duplicate suppression and reconciliation. A timeout can leave the command accepted but its reply lost. Retrying an enqueue without these semantics can repeat a side effect. Define what reset does to pending IDs and acknowledgements.

Verify delayed acceptance, repeated equal addresses/data, full FIFO, simultaneous read/write, coherent readback, reset while pending, ordering, timeout/retry and shutdown. Include continuous streaming when it shares the host worker or transport. Record actual acceptance/consumption/completion events, not only persistent register values.

Return a milestone/acknowledgement map, clock/reset and ownership contracts, failure/retry semantics, and tests that distinguish each guarantee. These rules apply when command integration is in scope; they do not add an audit phase to unrelated development.
