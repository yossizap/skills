# Make the checkout usable by another project

Start with one supported path from a clean checkout to a useful check. Show the prerequisites, command and expected result in the README. Have CI and the test image call the same maintained commands. Add files only for a consumer that uses them.

## Development and packaging

For a shared Conda workspace, put the interpreter, compiler, native libraries and pip in the environment definition. Point pip at the project's existing requirements file from the documented project root. For example, when Python 3.12 is supported:

```yaml
name: project-dev
dependencies:
  - python=3.12
  - pip
  - pip:
      - -r requirements.txt
```

Run `conda env create -f environment.yml` from that root. If development tools live in requirements-dev.txt, let it include `-r requirements.txt` and reference only the development file above. Assign each dependency to one installer. Check that pip does not replace Conda's native stack. A shared environment is convenient for editing several projects but may hide a missing declaration.

For a Python distribution, declare runtime requirements in package metadata. A development requirements file may install the project with extras. If consumers need a standalone list, generate or check it against metadata. Keep editable sibling checkouts, private index configuration and local wheels outside published requirements. Verify the built wheel in a fresh environment from outside the source tree. Test an import, installed data and a real CLI operation when applicable.

For C++ distribution, test the installed headers and library with a tiny separate consumer. Keep Conda package recipes with the packaging owner. A development environment alone does not define a distributable package.

## Clean verification

When Docker is supported, make a test target that installs declared prerequisites, copies the source, builds and runs the normal checks. Exclude local environments, credentials, caches and previous outputs from the context. Start from tracked files without host mounts. Stage offline dependencies separately and disable network access during the check. Document any native checks the container cannot represent. Build a production image only when deployment calls for one.

## Let downstream builds supply their own environment

For a reusable project, aim to build a release archive without source patches, a Git checkout or network access once dependencies are staged. Keep the normal build command short. Document how callers supply dependencies, select the target and collect outputs. Apply only the row for the existing build system.

| Project | What the caller needs to control |
|---|---|
| C and assembly | Honor the selected compiler, assembler, archiver, sysroot and flags. Distinguish preprocessed assembly from direct assembler input. Avoid host CPU detection and forced native tuning. |
| Make | Respect command-line tool and flag overrides. Support parallel builds and staged installation such as `make install DESTDIR="$stage" prefix=/usr`. Keep the staging root out of installed paths. |
| CMake | Accept an external toolchain file, separate build tree and supplied dependency search paths. Use standard install destinations. Avoid unconditional downloads and running target probes on the build machine. |
| SCons | Expose toolchain, flags, prefix and staging options through the construction environment. Document their mapping. Do not assume shell variables reach builders automatically. |
| Python | Declare the build backend and dependencies. Build a wheel from the source distribution with staged inputs. Keep environment creation and pip installation out of build hooks. |
| Go | Keep module metadata and checksums current. Accept caller-selected target, module source and C toolchain when using cgo. Provide an output path without installing into a personal workspace. |
| Rust | Accept the target, linker and staged Cargo sources. Preserve the appropriate lockfile for reproducible application builds. Keep build scripts offline and distinguish host tools from target libraries. |

Build code generators for the host. Run target programs only through a configured runner or on the target. Never require an activated personal Conda environment, a sibling checkout or a particular home directory. Keep any developer convenience wrapper optional.

For Yocto integration, follow `trace-yocto-build` in the consuming tree. Inspect the matching release's classes and existing recipes before proposing patches. Keep recipes, dependency mapping and image policy downstream unless this project owns them. A portable upstream build needs no BitBake dependency.

## Evidence

Build in a different directory with a clean home. Install to a temporary prefix, then run from an unrelated directory without the original checkout on the search path. Move the prefix and repeat when relocation is supported. Inspect exported configuration, package contents and loader paths for references to the builder's machine. If this fails, identify the undeclared input before changing application logic.
