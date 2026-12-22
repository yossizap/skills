---
name: create-viz
description: Create static or interactive data charts with Python, including chart selection, presentation quality, export and visual review.
---

> **Yán zhě suǒ yǐ zài yì, dé yì ér wàng yán** — 言者所以在意，得意而忘言

State the comparison the reader should see. Check that units, scale and labels support it at the final size.

# Create a data visualization

For an instrument display whose readback must match a capture, use `review-measurement-view`. For a generated architecture diagram, follow its maintained source and regeneration instructions with `maintain-technical-docs`.

Resolve the question, actual data/source identity, units, intended audience and output format. Reuse an existing artifact's style and the user's selected chart where it serves the task. Use supplied/local data directly; service connectors are relevant only when data retrieval is requested and configured.

Choose an encoding that supports the comparison: line for time, bars/dots for categories, distribution plots for spread, scatter for association and heatmaps for matrices. Preserve natural ordering and distinguish aggregation from raw observations. Avoid implying causation or an unsupported result through a title or axis choice. Read [chart design and Python patterns](references/chart-design-and-patterns.md) for the relevant chart/library details rather than loading another chart-authoring skill.

Use installed matplotlib/seaborn for static figures or Plotly when interaction adds value. Match dimensions, fonts and resolution to the destination; export SVG/PDF where vector output is useful and PNG where a bitmap is needed. For offline interactive delivery embed Plotly's required JavaScript rather than depending on a CDN.

Label units, normalization, time basis and data groups. Use comparable scales, meaningful magnitude baselines and distinguishable series beyond color alone. Report missing values or gaps honestly. Preserve a reproducible source/code path and input identity without forcing a new analysis pipeline for a supplied table.

Render and inspect the actual output at its intended size for clipping, font substitution, legends, contrast and meaningful values. Deliver the requested artifact and enough provenance to reproduce it. Do not automatically create alternate charts or extra files beyond the task's needs.

This skill owns chart authoring. Use statistical-analysis only when estimates/tests/uncertainty need substantive work, validate-data for a requested review of an existing numerical conclusion, and review-measurement-view for live instrument/readback/subscription behavior. Load multiple workflows only when the requested outcome crosses those boundaries.

## Offline engineering figures

Pair raw and corrected traces with residuals and a table of exact values. Keep missing intervals visible after reduction. For Plotly use explicit secondary axis assignments and titles. For one offline file embed the bundle. Directory export can reuse an old plotly.min.js: stage in a clean directory or verify the bundle digest. Open without network and check a known row against the exported data.

From this skill, run `python3 examples/offline.py report` with Plotly 7.2.0 and a new output directory. Keep the CSV beside the self-contained chart. Run `node examples/check.cjs report/index.html` with Playwright available to Node and Chrome installed. The [generator](examples/offline.py) and [offline browser check](examples/check.cjs) exercise exact values, gaps, secondary units, keyboard navigation and CSV download. A download event alone is not proof of a valid file.
