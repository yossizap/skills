---
name: research-technical-authority
description: Resolve engineering questions against exact standards, vendor manuals, pinned upstream code, or independent reference data. Use for protocol fields, hardware behavior, version-sensitive compatibility, and technical claims that require source reconciliation.
---

> **Jìn xìn shū, zé bù rú wú shū** — 尽信书，则不如无书

Check which edition, scope and exceptions apply before treating a passage as binding.

# Research a technical authority

Frame one decision and identify its applicable product, protocol layer, version,
release, device, epoch, or service context. Use the repository's reference index
and retained corpus before expanding discovery. Consult current official sources
when the task or time-sensitive claim requires it; respect an offline or pinned
task and record unavailable evidence rather than silently acquiring substitutes.

Prefer official machine-readable publications when available. Generated PDF
text is a search aid: verify governing tables, bit layouts, figures, and
footnotes against the source where extraction can omit meaning. Source code can
establish an implementation choice without making it normative.

Search the selected authority narrowly for discovery, then read the complete
governing clause, related occurrences, referenced tables, exceptions, and
extension rules. A capped search result is not a completeness check. Expand to
another authority when a dependency or unresolved question requires it.

Record exact edition/revision, clause/table/page, retained path or official URL,
and relevant hash or retrieval identity. Keep these categories distinct:

- normative requirement or vendor guarantee;
- observed implementation behavior;
- deterministic derivation with stated inputs;
- independent reference observation;
- same-source replay or round trip;
- inference, proposal, or unavailable evidence.

For a field, establish width, signedness, byte/bit order, scale, units, presence
condition, applicability interval, and version-specific behavior as needed.
Unknown payloads remain unknown without the required identifying context.
Do not infer a wire rule from plausible bytes or borrow semantics from a nearby
release because decoding appears to succeed.

For a numerical comparison, identify shared inputs, parsers, and models before
claiming independence. Data used to produce or fit a candidate cannot also be
held-out truth. Separate source availability, coverage, accuracy, and eligibility;
a good aggregate can hide missing cases. Distinguish an empirical regression
bound from a normative accuracy requirement.

Return the supported answer with a precise source and the remaining gap, if any.
Stop research once the decision and its material exceptions are resolved.
