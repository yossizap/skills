---
name: pdf
description: Use when tasks involve reading, creating, or reviewing PDF files where rendering and layout matter; prefer visual checks by rendering pages (Poppler) and use Python tools such as `reportlab`, `pdfplumber`, and `pypdf` for generation and extraction.
---

> **Zì xì shì dà zhě bù jìn, zì dà shì xì zhě bù míng** — 自细视大者不尽，自大视细者不明

Check extracted text against the rendered page, especially units, column boundaries and footnotes.

# PDF artifacts

Choose one implementation for the task. If the active host advertises a native artifact workflow that supports the requested operation, use it as the owner instead of stacking its instructions with this portable fallback. This skill remains available for hosts without that capability, explicit package/XML work, or a requested fallback.

Distinguish text extraction from page/layout inspection. Inspect the original rendered page when tables, equations, diagrams or layout affect the conclusion.

For this portable implementation, read the relevant section of [the detailed PDF guide](references/pdf-workflows.md) and its linked scripts/templates. Resource paths and commands in that guide are based at this skill's directory. Stage only the actual runtime needed; do not assume a different host's private artifact APIs exist here.

Use the user's content, audience, existing style and output requirements. Inspect the actual affected artifact for formatting, clipping and data correctness, then deliver the requested file and material limitations. Avoid producing alternate formats, a new style system or additional review reports unless the task benefits from them.
