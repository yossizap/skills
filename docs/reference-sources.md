# Reference routing

Use the normal upstream GitHub URL: in a mirrored network github.com resolves to the local mirror. Reuse an edition-matched checkout first. There is no separate mirror configuration, reference download step or source-tree dependency in the installer.

| Subject | Source and expected format |
|---|---|
| Yocto/BitBake | The selected release's documentation and manuals in its source checkout, or https://github.com/yoctoproject/poky (release branches that include documentation), or the canonical https://git.yoctoproject.org/yocto-docs ; reStructuredText. Do not substitute current master for a legacy BSP release. |
| Arm C intrinsics/ACLE | https://github.com/ARM-software/acle ; specification sources and rendered documents |
| Arm ABI | https://github.com/ARM-software/abi-aa ; specification sources and PDFs |
| Arm instruction/register metadata | https://kernel.googlesource.com/pub/scm/linux/kernel/git/maz/AARCHMRS (canonical source; no verified official GitHub mirror) ; large machine-readable JSON data, resolve on demand |
| RFCs | https://www.rfc-editor.org/ ; original text, edition metadata and errata. Full offline rsync mirror is optional. |
| CUDA | https://docs.nvidia.com/cuda/archive/ ; select exact toolkit/architecture documentation, often HTML/PDF archives rather than Markdown |
| Intel ISA/optimization | https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html ; publisher manuals, generally PDF |
| IEEE/ITU | Publisher or available authorized local source for the governing edition; a registry or erratum is not the base standard |

The previous development corpus remains an independently versioned local directory, ignored by the skills source repository. Its four submodules and large snapshots are not dependencies of skills installation. This table replaces the need for a second Yocto or Arm checkout. No reference acquisition helper is needed.

## Engineering references on the GitHub mirror

Select the tag or commit matching the toolchain. Read only the relevant pages from the existing mirror. These repositories are independent of installation.

| Task | Starting point |
|---|---|
| Isolate a regression | [Git bisect manual](https://github.com/git/git/blob/master/Documentation/git-bisect.adoc) for scripted verdicts, skip, log and replay |
| Review native diagnostics | [LLVM](https://github.com/llvm/llvm-project) under `clang/docs` for sanitizers and `clang-tools-extra/docs/clang-tidy` for check semantics |
| Check a shared library release | [ABI Compliance Checker](https://github.com/lvc/abi-compliance-checker) for public C/C++ interface comparisons |
| Explain pipeline stalls | [Perfetto](https://github.com/google/perfetto) for system traces and [Tracy](https://github.com/wolfpld/tracy) for instrumented application zones |
| Reproduce build and test settings | [CMake](https://github.com/Kitware/CMake) under `Help/manual` for presets and CTest, [pytest](https://github.com/pytest-dev/pytest) under `doc/en` for fixtures and flaky tests |
| Check skill portability | [Agent Skills](https://github.com/agentskills/agentskills) for the specification and optional skills-ref CLI |
| Implement MCP | [Protocol schemas](https://github.com/modelcontextprotocol/modelcontextprotocol), [Python SDK](https://github.com/modelcontextprotocol/python-sdk), [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) |
| Exercise an integration | [Inspector](https://github.com/modelcontextprotocol/inspector), [conformance scenarios](https://github.com/modelcontextprotocol/conformance) |
| Package or render a tool | [MCPB](https://github.com/modelcontextprotocol/mcpb), [MCP Apps](https://github.com/modelcontextprotocol/ext-apps) |

## Optional publisher snapshots

Some skill folders contain a `SNAPSHOTS.json` inventory of reference material used during development. It records source URLs, dates and historical digests. The corresponding manuals and upstream source excerpts are separate local inputs. Consult a matching local file at the inventory path, an installed manual or the linked publisher source. A current upstream branch may differ from the recorded edition. The installer does not fetch these files.
