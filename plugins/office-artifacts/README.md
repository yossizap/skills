# Office Artifacts

Word documents, spreadsheets, presentations, OpenSlides and reusable artifact themes.

## When to use

The task creates, edits or reviews a professional office/presentation artifact.

## Skills

| Skill | Use for |
|---|---|
| [docx](skills/docx/SKILL.md) | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx files) or Word templates (.dotx files). |
| [xlsx](skills/xlsx/SKILL.md) | Use this skill any time a spreadsheet file is the primary input or output. |
| [pptx](skills/pptx/SKILL.md) | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. |
| [openslides](skills/openslides/SKILL.md) | Create, edit, review or export native OpenSlides Studio presentations using .openslides.zip or deck.json with slides/*.tsx. |
| [theme-factory](skills/theme-factory/SKILL.md) | Apply a consistent palette and typography to slides, documents and HTML using bundled presentation themes or an existing design system. |

## Usage

Example task: “Apply the existing presentation style and verify the exported layout.”

Load the matching `SKILL.md` and only the references needed for that task. Skill names identify instructions; they are not shell commands.

## Prerequisites and limits

Use the selected format tools and render/review outputs where layout matters. Theme selection does not require a new approval round for every artifact.

## Installation

For directory-based OpenCode discovery, use this bundle's `skills/` directory. For a compatible marketplace host, select this bundle through the root marketplace. See [installation and host behavior](../../README.md#installation-and-host-behavior).

## Sources and adaptations

The [canonical manifest](../../skills-manifest.json) records origin and pinned revisions. Skill-local `IMPORT.json` files, where present, record adaptations and merged sources; retained license/NOTICE files accompany imported material. Local procedures and specialist references keep their actual evidence limits.
