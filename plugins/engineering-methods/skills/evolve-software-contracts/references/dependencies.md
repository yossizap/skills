# Dependencies and build inputs

Identify first-party ownership, upstream ownership, reviewed patch overlays,
vendor binaries, and local experimental overrides separately. Follow the
project's established fork, patch, or devtool workflow. Editing a fetched build
tree alone does not produce a reproducible maintained fix.

Bind the source revision, patch order, compiler/runtime, license inputs, and
effective build options. Prefer immutable inputs for reproducible release work;
keep machine-local paths and credentials in explicit local configuration.
Do not impose a universal vendor-binary policy: some projects retain exact SDK
bytes with notices and hashes, while others stage restricted assets externally.

For a dependency update, trace pin → applied source → adapter → built artifact
→ installed/runtime behavior. Reproduce from a clean staging area using the
project's tools and declared inputs. Check a packaged install separately from
source imports and distinguish a cross-build from execution on the target.

When replacing a patch with an upstream commit, compare final applied trees
and relevant behavior before removing the overlay. Document compatibility
patch rationale and removal conditions. Do not replace a pinned dependency or
acquire missing assets merely to make an unrelated check appear green.
