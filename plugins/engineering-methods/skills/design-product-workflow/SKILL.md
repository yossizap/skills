---
name: design-product-workflow
description: Define product scope, interaction flows, screen content, or delivery slices around a user's real task and verified capabilities. Use for product and UI design decisions, including implementation that needs an unresolved workflow design.
---

> **Wēn gù ér zhī xīn** — 温故而知新

Find what experienced users rely on before changing their workflow.

# Design a product workflow

For status displays, trace the label to the observation that supports it. Show when the observation was made and what users see if it goes stale. A successful request may tell the operator very little about the current result.

Start with the person, their decision, and the useful result. Establish the
inputs, choices, feedback, and next action before choosing screens, frameworks,
or infrastructure. For a small established interaction, use the existing flow.

Map executable actions to an actual public API, capability response, or maintained
artifact. Label a capability as proposed when that mapping does not exist.
Keep implementation mechanics out of the product unless they help its user make
a decision. Tests and operational status support the task; they should not
become the product's main content by default.

Preserve persistent context and stable identities across steps. Distinguish
identity, focus, selection, visibility, validation, and execution state rather
than encoding them in one color or flag. Reuse the established visual language.
Keep units, time origin, coordinate frame, source, and uncertainty next to values
when they affect interpretation.

For a substantial flow, specify entry conditions, primary content, choices,
action/result pairs, empty and failed states, and the handoff to the next useful
task. For asynchronous actions, explain what is pending, what finished, and how
the user can recover without losing work. Use purpose-built controls when a
generic property editor would hide the meaning of an operation.

Choose the smallest end-to-end delivery slice that produces a useful result.
Treat examples, mock data, unavailable integrations, and real results visibly
according to their actual status. Preserve keyboard access and context during
refresh, navigation, and repeated actions.

Evaluate the flow through observable behavior: perform the action and inspect
the resulting state or artifact. A rendered route or successful click alone does
not establish a working workflow. Use a format-appropriate visualization or
prototype when it resolves a design question; follow the available specialist
skill for creating the requested site or artifact.
