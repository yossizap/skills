---
name: maintain-technical-docs
description: Write or edit technical guides, API docstrings, code comments, diagrams and reports. Remove boilerplate and artificial phrasing while preserving exact technical meaning.
---

> **Xiū cí lì qí chéng** — 修辞立其诚

Edit for clarity without strengthening the claim. Keep the conditions, units and limits that make it true.

# Maintain technical documentation

## Write for the person using the code

When turning a brief into a design, reconcile later decisions with earlier defaults. Remove superseded claims from active tables and examples. Keep authoring instructions out of product requirements and label estimates with the assumptions that control them.

Lead with the action, result or limitation. Replace praise and vague promises with observable behavior. Cut assistant greetings, recaps, canned contrasts and claims about how simple or powerful something is. Preserve uncertainty, units, warnings and local terminology. Read once for correctness and once to delete words that add no information. Do not manufacture a personal voice, benefits or measurements.

Describe the current contract directly. When a project milestone introduced behavior, make the responsible component the subject. For example, “The uploader retries transient failures twice.” Keep a phase name when it identifies a runtime state. Move conversation history, phase labels and review rounds out of maintained instructions unless they identify a real compatibility boundary. Prefer inline Mermaid for repository diagrams that readers should scan and edit as text. Use Draw.io for requested files or layouts needing manual control.

Keep the scope of negative claims exact. “We did not test Bluetooth” leaves Wi-Fi unknown. Say “no other transport was tested” only when the evidence excludes every alternative.

For docstrings, follow the surrounding language and generator conventions. Start with the caller-visible contract. Add only non-obvious details such as units, ownership, mutation, blocking, errors or boundary behavior. Avoid restating a typed signature or narrating the implementation. Preserve required public documentation and tags. A private helper with an obvious name may need no prose.

For example, replace “This helper efficiently processes the supplied samples” with “Return complete frames and retain the trailing partial frame for the next call” only if that is the tested behavior. In code comments, explain why an invariant or workaround matters. Delete comments that only translate the next line into English.

Identify the reader's task and the page's owner. Distinguish an authored guide,
generated reference or mirror, dated evidence, and archive. Check the current
source revision before making implementation claims; use the recorded run for
numerical or qualification claims.

Choose the relevant procedure:

- [Authored guides](references/authored-guides.md) for task explanations,
  examples, navigation, and prose review.
- [Generated documentation](references/generated-docs.md) for mirrors,
  catalogs, source pins, publishers, and drift checks.
- [Figures and diagrams](references/figures-and-diagrams.md) for explanatory
  engineering visuals and measured plots.

Document each fact in one place and link to it from indexes and summaries.
Label proposals and past results so readers can distinguish them from current
behavior. Check the current implementation before reusing an old example.

For a runnable guide, verify the environment, working directory, complete input,
command/API, output location, expected status, and recovery for a missing or
failed result. Explain what a result establishes and which requested checks have
not run. Do not convert empty errors or artifact presence into a pass.

For a performance claim, name the comparison set, workload and metric. Keep “fastest” when the data supports that scope. Preserve negations and limits on guarantees. Ask for evidence or narrow the wording when a claim goes beyond the measurements. Never add numbers to make a claim sound concrete.

For a prose review or substantial edits to authored Markdown or Python docstrings, use the
[offline Vale check](vale/README.md) on the relevant files when available.
Use `--kind docstring` for Python files. Read suggestions in context. Keep intentional terms and examples. Never
block delivery on style suggestions or a missing linter.

Run existing link, source, freshness, and publication checks relevant to the
change. Apply prose lint only to authored selections; preserve technical meaning
in retained specifications and generated mirrors. Structural lint cannot prove
factual accuracy or teaching quality. Inspect the rendered output when layout
matters, using the available format-specific skill for DOCX, PDF, slides, or
other specialized artifacts.

## Generate the right table

Generate API reference from public declarations, case catalogs from parameterized collection and results from run records. Join approved requirement IDs to cases starting from the requirements, retaining empty matches. A renamed test needs a reviewed mapping, not a new requirement. Regenerate in a clean directory and diff. Exercise a removed parameter, a skipped case and a stale output separately.
