# Spatial contracts and evidence

Record source units/axes, runtime units/axes, the explicit conversion, local-to-parent transforms and revision identifiers. Exporters may insert parent transforms: inspect composed world frames rather than comparing raw translation fields.

For each verified mating interface retain the locator ID, frame convention, measurement or drawing source, and relevant tolerance. Treat translation, orientation and clearance as separate claims. Unknown dimensions remain unknown.

Check envelope and contact-plane measurements separately. For connector qualification retain a view showing plug shoulder and first-bend clearance, plus the actual dimensions used. For picking retain a reproducible camera/state and the selected occurrence ID. Keep a matched before/after view when evaluating visual regressions.

The workflow is generalized from local Blender and assembly-development experience. It does not require a specific application repository, equipment model or bench. Runtime import and interaction checks remain necessary even when source and export validation pass.
