---
name: codeql
description: Run a requested scoped CodeQL dataflow or bug-pattern analysis using a matched source database, local query packs and concrete finding triage.
---

> **Gōng yù shàn qí shì, bì xiān lì qí qì** — 工欲善其事，必先利其器

Inspect maintained tools and working implementations before replacing them.

# Scoped CodeQL analysis

Use when CodeQL or semantic/dataflow analysis is requested or a known defect needs a query across callers. Normal C/C++ work keeps its current compiler/clang-tidy checks. Select the smallest useful source and query scope; do not automatically run every security/experimental suite.

Resolve the selected CodeQL executable, source revision/configuration, language, database and local query/model packs. Reuse a compatible existing database after checking its source/variant identity. For a new compiled-language database, use the maintained build or an explicitly selected supported build mode. Cached compilation can yield little extracted source even when database creation succeeds.

Inspect extraction diagnostics, source archive and representative expected files/functions before trusting a clean result. Check the query suite actually resolves to queries. Keep unavailable/partially extracted code and failed queries separate from zero findings. Avoid rebuilding the entire target merely because a database discovery command failed.

Use [database and query guidance](references/database-and-query.md) for source/sink models, extraction and bounded analysis. Load only the local packs required for the question and retain their versions. Stage missing packs through the owner's offline distribution process rather than installing from a registry during analysis.

Trace candidate results through actual sources, guards, sanitizers and consumers. Distinguish a value reaching a modeled sink from a demonstrated defect; validate the API contract and a feasible trigger. Suppression or model changes should have known positive/negative examples. Return concrete findings, checked scope and unextracted/unproved areas. Use the SARIF workflow for saved-result processing; an audit report is optional, not a required output for every query.
