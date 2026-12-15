---
name: verify-host-rtl-integration
description: Test real host API and transport code against RTL simulation while separating modeled peripherals, transport delivery and application behavior.
---

> **Tīng qí yán ér guān qí xíng** — 听其言而观其行

Match one host request to the corresponding RTL transaction and visible completion.

# Verify host-to-RTL integration

Choose the production boundary and trace one request from the selected host library/API through serialization, transport adapter, RTL parser, application handshake and reply decode. Pin the built/imported host module and matching native library so a system installation cannot silently replace the tested fork.

Document each real component and each stub, including stubs that always return success or valid integrity checks: socket/GMII/USB shell, physical transceiver, vendor primitive, clock crossing, application or memory. Use a boundary that preserves the behavior under investigation. A register-array round trip cannot establish the actual application's FIFO behavior; a GMII model does not establish PHY or physical Ethernet behavior.

Start simulation/services with unique ports, isolated output paths and bounded readiness checks. Reap processes and close sockets on success or failure. Preserve logs and capture loss statistics. A service-ready marker establishes startup, not a passed transaction test.

Use independent scoreboards and identifiable requests. Exercise repeated equal writes, request/reply ordering, stalled consumers, FIFO full, reset while pending, coherent multi-word readback, partial packets and shutdown. Keep background streaming active when concurrency is part of the requirement. Separate the host worker/GIL/locking lifecycle from RTL completion semantics.

Compare accepted, consumed, rejected, completed and outstanding work using the selected contract. Correlate host events, captured bytes and RTL handshakes without equating a send count or transport acknowledgement with application execution. If a timeout leaves an operation's outcome unknown, reconcile identity before retrying a non-idempotent command.

Report the exact path exercised, source/library identity, meaningful transaction counts, result and remaining physical/model boundaries. Hardware qualification needs its own active-image and functional evidence.
