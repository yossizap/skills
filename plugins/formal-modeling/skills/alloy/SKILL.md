---
name: alloy
description: Model relational constraints, identities and ownership in Alloy, with explicit scopes, non-vacuity witnesses and counterexample interpretation.
---

> **Tú nán yú qí yì, wéi dà yú qí xì** — 图难于其易，为大于其细

Find a valid instance before trusting a check that reports no counterexample in a finite scope.

# Relational modeling with Alloy

Use for entity relationships, stable identities, aliasing, ownership, allocation or topology invariants where a small relational model can reveal counterexamples. A model of a service needs explicit correspondence to its actual schema and transitions.

## Model the claim

Translate the smallest question into signatures, fields, multiplicities, predicates and assertions. Record which statements are requirements, assumptions and implementation observations. Facts constrain every instance; placing the intended invariant in a fact can make checking that same invariant uninformative. Use a deliberately relaxed or faulty model to validate the checker and map counterexamples back to actual behavior.

Use `run` to find an instance satisfying a predicate and `check` to search for a counterexample to an assertion. Run a nonempty, meaningful scenario under the same facts before treating a no-counterexample result as useful. An inconsistent model has no instances and can make all assertions appear to hold.

Declare signature scope, `exactly` bounds where intended and integer bitwidth. A scope limits search; no counterexample at a small scope is not an unbounded theorem. Integers are bounded signed values with version/solver overflow semantics; inspect the chosen settings when arithmetic matters. Separate unordered identity sets from an ordered sequence when the property requires order.

For Alloy 6 temporal models, record mutable signatures/fields, initial constraints, transition predicates, stuttering and fairness/progress assumptions. State time-step bounds and the selected analysis engine. Ordinary structural checking does not establish temporal liveness.

## Execute and inspect

Use the owning staged Alloy distribution and its CLI/API help; the exact headless command depends on release. Java requirements and native solver availability belong to that distribution. The included
controls were exercised with Alloy 6.0.0 and Java 11; Alloy 6.2.0 needs Java 17. Keep model, chosen commands, options, solver and witnesses/counterexamples with the result.

The [positive lease model](examples/leases.als) includes a nonempty witness and a conditional uniqueness assertion. The [faulty model](examples/leases_bad.als) confuses a per-client limit with global exclusivity. Its counterexample distinguishes the missing ownership constraint. The accompanying [Java checker](examples/CheckModels.java) executes these commands with the Alloy API and rejects unexpected SAT/UNSAT outcomes; see [example instructions](examples/RUN.md).

Read [the official distribution guide](https://alloytools.org/documentation.html) and [Alloy 6 semantics](https://alloytools.org/alloy6.html) for the selected release. Report satisfiable witness, counterexample, no counterexample within scope, or incomplete/error explicitly. Retain an implementation-level test for any conclusion about shipped code.
