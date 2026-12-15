---
name: variant-analysis
description: Find other instances of a known logic, parser, lifetime or concurrency bug by calibrating and gradually generalizing a root-cause search.
---

> **Xué ér bù sī zé wǎng, sī ér bù xué zé dài** — 学而不思则罔，思而不学则殆

Combine source knowledge with critical examination of assumptions.

# Find variants of a known bug

Start from a concrete defect and its violated contract. Identify the trigger, relevant types/state, incorrect operation and observable consequence. This is a follow-up hunt; ordinary code review without a known pattern uses the existing review workflow.

First make an exact search that finds the known instance. Preserve the query and why that result is positive. Generalize one dimension at a time: identifiers, equivalent operations, types, wrappers, neighboring implementations or other producers/consumers. Use literal search before introducing an AST, Semgrep or CodeQL query unless the needed semantics already warrant it.

Read matches after each expansion. Include a known-good lookalike to test the distinguishing condition. If noise grows, refine scope or semantics rather than automatically sweeping every repository. Search adjacent implementations when the root cause crosses an API boundary; names alone do not identify variants.

Triage each candidate against the same preconditions, data flow and consequence. An allowed empty/zero input, documented wraparound or unreachable state is not a bug merely because it resembles the original. Establish a feasible trigger or reproducer for a confirmed finding. Record unresolved candidates separately.

Use [the search and triage reference](references/search-and-triage.md) when the pattern spans wrappers, types or generated code. Return confirmed locations and triggers, the query/scope and material uncertainty. A large report or new CI rule is useful only when the task needs it. A narrow hunt does not require parallel agents or a new audit phase.
