---
name: operate-hardware-lab
description: Plan, execute, or maintain hardware-in-the-loop tests, labgrid fixtures, board bring-up, recovery, instrument measurements, and build-to-device qualification. Use for work involving actual bench resources or their orchestration.
---

> **Yǒu bèi wú huàn** — 有备无患

Record the initial state and a recovery path before changing the setup. Verify the final state.

# Operate a hardware lab

Resolve exact DUT identity, fixture wiring, resource ownership/lease, current
state, and the requested action from the owning inventory and environment.
Begin with read-only observations. Distinguish board capability profiles from
physical identity and wiring; example configuration is not a real asset identity.

For shared fixtures, identify the coordinator that grants leases across hosts. Check contention and partial-acquisition cleanup separately; a denied second lease does not prove the first was released after a later failure.

Keep image/source ownership with build repositories and resource acquisition,
drivers, tests, and evidence with the lab owner. Prefer the maintained labgrid
strategy or driver over ad hoc device commands or changes to installed packages.

For reboot, recovery, flashing, destructive tests, or energizing supplies, follow
the actual project's electrical and authorization requirements. Reuse explicit
authorization already given for the same scope. If a required identity, rating,
wiring, lease, or recovery path is unresolved, stop that physical action while
continuing useful inspection. Do not infer voltage/current limits or use global
reset/output commands on shared equipment.

Bind each test to deployed artifact hashes and live device/runtime identity.
For [Yocto and deployment work](references/build-to-device.md), trace recipe,
applied source, package/image, and booted system separately. Build success and
mock/replay behavior do not prove a peripheral or board works.

Before changing a disruptive target state, identify the applicable management,
evidence collection, and recovery paths. Use bounded commands and cleanup scoped
to owned processes/resources. Preserve console output, failed runs, timestamps,
measured samples, and final fixture state. Restore any settings changed for the test. Read them back and compare them
with the recorded initial state.

Report the physical action, actual artifact/device, checks and observations,
unavailable evidence, and final state. Use matched useful-work experiments for
performance/power claims rather than interpreting a single bench observation
as qualification.

## Bounded feedback between attempts

Rehearse with a fake instrument. Set safe bounds, maximum attempts, deadline, settling time and observation window before starting. Match each reading to confirmed stimulus delivery and a fresh acquisition. Inject stale data and a lost delivery reply. Neither permits adjustment. Stop on uncertain state, follow the approved safe recovery procedure and record restoration readback. Preserve every attempt. A simulation does not qualify equipment.
