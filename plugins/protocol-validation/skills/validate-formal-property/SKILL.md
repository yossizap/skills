---
name: validate-formal-property
description: Establish a scoped formal property, choose a checker, and review proof, bounded search or counterexample evidence for an engineering change.
---

> **Zhī zhī wéi zhī zhī, bù zhī wéi bù zhī** — 知之为知之，不知为不知

State the assumptions and bounds that limit the conclusion.

# Validate formal property

Use `property-based-testing` for generated examples and `validate-standard` for mapping behavior to normative clauses. Start directly with the named checker when the property and tool are already chosen.

## When to use

A specific engineering invariant warrants a model checker, solver or proof review.

## Prerequisites

A falsifiable property, implementation owner, checker and an explicit correspondence between model and implementation.

## Workflow

Start with a falsifiable property, the owning component, and an implementation observation that can connect the model to the shipped behavior. For retries or ownership use a state model such as TLA+/TLC. For bounded C/C++ arithmetic use CBMC. For identity or scheduling constraints consider Alloy or Z3. For RTL safety or bounded temporal checks, use a maintained Yosys/SymbiYosys harness with explicit reset, clocks and environment assumptions. For RTL transformations, define the gold/gate correspondence before equivalence checking. Prefer the maintained checker when one already exists.

Record the formal statement, source/model revision, checker version, assumptions, environment, bounds and trusted translation steps. Exercise an accepted control, a witness that the condition is reachable and a deliberately wrong variant rejected for the intended reason when testing an executable checker. Replay a relevant trace against a benign fixture of the real component.

Report precisely whether a theorem was proved, a finite model exhausted, a counterexample found, or obligations remain open. Explain the effect of timeouts, external-call models and unchecked correspondence. A conditional proof of a model needs a separate argument that the target uses that model. See formal-validation reference.

## Expected output

Record the statement, assumptions, tool/version, bounds, controls, witness, result and outstanding obligations.

## Limitations

A bounded search or proof applies to its recorded model and assumptions.

## References

Read [sources and offline references](references/sources.md) for the applicable architecture, standard or API.
