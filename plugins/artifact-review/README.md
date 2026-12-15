# Artifact Review

PDFs, notebooks, browser automation and screenshots.

## When to use

The task needs format-specific inspection or a real browser/runtime observation.

## Skills

| Skill | Use for |
|---|---|
| [pdf](skills/pdf/SKILL.md) | Use when tasks involve reading, creating, or reviewing PDF files where rendering and layout matter; prefer visual checks by rendering pages (Poppler) and use Python tools such as `reportlab`, `pdfplumber`, and `pypdf` for generation and extraction. |
| [jupyter-notebook](skills/jupyter-notebook/SKILL.md) | Use when the user asks to create, scaffold, or edit Jupyter notebooks (`.ipynb`) for experiments, explorations, or tutorials; prefer the bundled templates and run the helper script `new_notebook.py` to generate a clean starting notebook. |
| [playwright](skills/playwright/SKILL.md) | Use when the task requires automating a real browser from the terminal (navigation, form filling, snapshots, screenshots, data extraction, UI-flow debugging) via `playwright-cli` or the bundled wrapper script. |
| [screenshot](skills/screenshot/SKILL.md) | Use when the user explicitly asks for a desktop or system screenshot (full screen, specific app or window, or a pixel region), or when tool-specific capture capabilities are unavailable and an OS-level capture is needed. |

## Usage

Example task: “Exercise the requested browser path and retain the meaningful output evidence.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Use the selected renderer/browser/interpreter. The local server helper owns POSIX process groups; use the native project runner on unsupported platforms.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
