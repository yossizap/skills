---
name: mutation-testing
description: Plan or analyze a targeted mutation-testing campaign to distinguish meaningful assertion gaps, equivalent mutants and incomplete executions.
---

> **Wú zì qī yě** — 毋自欺也

For a surviving change, distinguish an equivalent result from a missing observation in the test.

# Targeted mutation testing

Use when the question is whether tests detect a particular behavior change, or when campaign results already exist. Ordinary test execution and line coverage do not automatically require mutation testing.

Select the changed/important function, behavior and maintained test command. Run the unmodified baseline and establish its stability and useful runtime. Choose a tool supported by the actual language/compiler/runtime: existing mewt/muton, a compatible LLVM/C++ mutator such as Mull, or a maintained Python tool. Check that executable's operators and CLI; one tool's configuration is not portable to another.

Estimate work from selected mutants and relevant tests, then choose a bounded campaign. Keep mutations in isolated build/work state and retain source/tool/operator identity. Treat compile-invalid mutants, test infrastructure errors, flaky failures, skips and timeouts separately from assertions that detect a valid changed behavior. Campaigns should not rewrite the working source or expand to unrelated languages by default.

For each useful survivor, trace execution and output consumption, then seek an input that distinguishes original and mutated behavior under the real type and API contract. A survivor may be equivalent, unreachable, unobserved or inadequately tested. It is not automatically a defect in the original implementation. Report equivalence only with an argument; retain uncertain cases as unresolved.

Read [campaign planning](references/campaign-planning.md) for scoped execution and [result triage](references/result-triage.md) for C/C++/Python distinctions and saved-result interpretation. Recommend the smallest useful new assertion or input; implement test changes when requested. A kill-rate increase alone does not establish correctness.
