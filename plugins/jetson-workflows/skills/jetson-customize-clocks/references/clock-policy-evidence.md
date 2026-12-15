# Clock-policy evidence

Resolve exact SoC/SKU and BSP source selection before editing. BPMP firmware caps, runtime nvpmodel policy and boot scripts are separate layers; a source cap edit alone does not establish the observed clock. Node/property names and boot selection logic vary by generation and release.

Use the maintained device-tree/source overlay workflow and preserve pristine input plus patch. Dynamic board/FAB dispatch can override a static BPFDTB_FILE line. Verify the final selected compiled output, not just the edited text. Do not transplant Orin/Thor node deletion recipes into another SoC.

Package-managed boot scripts can be overwritten by an update. Put durable changes in the owner's supported package/overlay mechanism and carry them through the actual image build. Record output hashes and explicitly separate build evidence from deployed/runtime readback. A recovery/flash path belongs to the existing target procedure.
