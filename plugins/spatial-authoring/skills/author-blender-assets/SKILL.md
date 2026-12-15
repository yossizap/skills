---
name: author-blender-assets
description: Author editable Blender assets and qualify glTF/GLB exports for interactive applications, including coordinate conventions, contact planes, materials and connector datums.
---

> **Zì xì shì dà zhě bù jìn, zì dà shì xì zhě bù míng** — 自细视大者不尽，自大视细者不明

Judge the silhouette at the intended camera distance, then inspect joints and clearances up close.

# Author Blender assets

Keep an editable `.blend` master and a repeatable export recipe separate from runtime GLB and preview images. Establish the consuming application's units, handedness, axes, origin, pivot and contact plane before modeling. Record the conversion at the export boundary; a particular application's axis convention is not universal.

## Author and export

- Use named collections and local datums. Distinguish a reusable model template from an installed occurrence and its build/revision identity. Linked geometry can be shared; occurrence and port identities remain distinct.
- Measure the actual asymmetric envelope and support/contact plane independently. A bounding-box center is not automatically a valid mounting datum.
- Represent a verified connector with a stable `PORT::id` locator and a complete mating frame, including roll. Use `DATUM::id` for an unverified opening or visual reference; naming alone does not establish a physical interface.
- Model permanent engraving in the asset; leave dynamic status and labels to the application. Check material readability, thin parts, normals and transparency under the runtime lighting.
- Stage export settings with the source. Inspect the exported hierarchy, transformed dimensions, locator frames and materials in the actual importer. Preserve the master when optimizing mesh size or compression.

## Qualification

Compare matched camera and lighting views before and after changes; label separate task-specific views. Exercise selection, labels, occlusion and the intended installation pose. A successful export or a container validator does not establish that the runtime interaction works.

For assemblies, connectors, routing or picking, use [spatial contracts](references/spatial-contracts.md). Report what was checked in Blender, what was checked in the consumer, and any unverified fit or manufacturing assumptions.
