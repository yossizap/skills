---
name: plan-software-change
description: Plan a software change from the observed contract and owner through a bounded solution, executable steps, compatibility decisions, and acceptance evidence. Use for implementation planning across modules or uncertain architecture.
---

> **Sān sī ér hòu xíng** — 三思而后行

Resolve choices that could invalidate the plan. Stop planning when the first step and its acceptance check are clear.

# Plan a software change

Start from the user's observable goal, the owning repository, current behavior, and constraints. Trace the relevant request or data through producers, consumers, storage, and tests. Name what is observed, inferred, and still unknown. A plan must not treat a proposed design as an existing contract.

Separate required outcomes from suggested mechanisms and instructions about how to deliver the work. For recurring work, compare demand per deadline with what the bottleneck can finish at launch and at the intended scale. Check startup separately. If the numbers conflict, show the gap, name the decision it forces and propose a measurement before splitting work into modules. Recheck each proposed remedy against the original constraint. A head start buys time but cannot cure a sustained deficit. Verify timing claims with a concrete schedule before calling a deadline impossible.

When feasibility controls the design, use a calculator or a short executable check if available. Show units and the limiting assumption. Check a second scale or an adverse schedule and make the first demo capable of disproving the promise. With no tools, show the arithmetic for review.

Compare the smallest viable approaches against the same requirements. Identify the owner of each changed contract, compatibility and migration effects, failure behavior, and any generated or installed derivatives. Prefer a narrow extension of maintained code when it satisfies the requirement. State why the selected approach handles the difficult boundary; avoid speculative abstractions.

Turn the chosen design into an executable sequence of affected files or modules, dependencies between edits, representative cases, regression checks, and the final maintained gate. Include a first probe when an assumption could change the design. Preserve unrelated outputs and existing behavior unless the request changes them. Specify exact behavior for partial inputs, retries, cancellation, or restart only when relevant.

For each acceptance claim, choose evidence that can establish it. A mock, build, or unit test cannot stand in for an installed path or target run. Keep unavailable resources and unresolved choices explicit. Stop planning when an implementer can start, make local decisions, and tell whether the result meets the goal.

For a worked example, see [Planning a compatible parser extension](references/worked-example.md).
