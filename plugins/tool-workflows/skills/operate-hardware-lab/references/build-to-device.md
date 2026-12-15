# Trace a build to the device

Locate the maintained layer/recipe/component and selected build environment.
Keep first-party source, vendor pins, reviewed patches, local overrides, and
generated build work distinct. Use immutable release pins and explicit staged
assets where the project requires reproducibility/offline execution. Local
development overrides belong in the established local configuration workflow.

Trace the evidence levels separately:

1. Recipe declarations and resolved variables, including package/features.
2. The selected unpacked and patched implementation.
3. Compile/install/package/deploy outputs, config, manifests, and hashes.
4. Exact artifact staged or booted on the identified target.
5. Live focused behavior with durable logs.
6. Broader lifecycle or sustained qualification, if requested.

Run only the levels needed for the change and claim, following the existing
build/test tools. A declared feature may not be packaged; a packaged driver may
not probe; a successful boot may not exercise the peripheral. Preserve the
current known-good artifact and use the project's recovery/staging strategy.

Carry a fix through maintained source or a replayable layer patch. An edit in
`tmp/work`, a fetched submodule, or a temporary devtool tree is insufficient
until the maintained workflow reproduces it. Before replacing patches with a
source revision, compare the final applied trees, built outputs, and relevant
behavior, and verify the immutable source is available to intended builders.

Keep build directories, downloads, sstate, models, recordings, and run output
under the repository's established retention policy. Do not reorganize a shared
Yocto workspace or add unrelated application dependencies to an existing recipe
as a shortcut to deployment.
