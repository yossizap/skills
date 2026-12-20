# Engineering Skills

[![Validation](https://github.com/yossizap/skills/actions/workflows/validate.yml/badge.svg)](https://github.com/yossizap/skills/actions/workflows/validate.yml)
[![Hosts](https://img.shields.io/badge/hosts-Codex%20%7C%20OpenCode%20%7C%20OMP%20%7C%20Claude-blue)](docs/compatibility.md)
[![Evaluations](https://img.shields.io/badge/evaluations-offline%20replay-blue)](evaluations/README.md)

[Release notes](CHANGELOG.md) · [Benchmark results and methods](evaluations/README.md) · [CPU engineering reference](evaluations/ci/performance.md)

Engineering and research workflows for **Codex, OpenCode, Oh My Pi and Claude Code**. The collection covers C/C++, Python, Bash, FPGA, PCB design, DSP, CUDA, reverse engineering and document production, with both adapted upstream skills and original workflows.

**149 skills in 31 topic bundles**, using the Trail of Bits marketplace layout. Skills are instructions and supporting resources; they do not automatically install compilers, applications, model providers or MCP servers.

## Workstation setup

From a retained checkout, use these independent commands to configure all four hosts or install optional search tools.

```sh
sh install.sh --checkout "$PWD" --workstation
sh install.sh --checkout "$PWD" --code-search install
```

The first installs skills, profiles and managed routing. The second stages [local search tools](docs/code-search-tools.md) on Linux x86_64. Use `--code-search offline` to reuse staged files without downloads. Neither command starts a server or indexes your repositories.

## Find your task

- [Qualify a release or run CPU benchmarks on GitHub](evaluations/ci/README.md).
- [How profiles, routing and skills work together](docs/architecture.md).
- [Browse every skill](CATALOG.md) or [choose between related workflows](docs/routing.md).
- [Stage offline code search](docs/code-search-tools.md) or [build a project index](plugins/engineering-methods/skills/build-project-index/SKILL.md).
- [Check first-skill selection](evaluations/routing/README.md) or [inspect the compact routing instructions](profiles/shared/routing.md).
- [Install and resolve host conflicts](#installation-and-host-behavior).
- [Select an agent personality](profiles/current/README.md) or [find the Codex profiles](profiles/codex/README.md).
- [Run repository checks](#validation) or [browse the documentation](docs/README.md).

## Installation and host behavior

Requires Python 3.8+, Git and a Unix-like environment. CI runs on Linux. To install all portable skills for one host, run

```sh
curl -fsSL https://raw.githubusercontent.com/yossizap/skills/main/install.sh | sh -s -- --host opencode
```

Use `--host codex`, `--host omp`, `--host claude` or `--host all` instead.

For a reviewed local checkout or offline transfer:

```sh
git clone https://github.com/yossizap/skills.git
cd skills
python3 scripts/install.py --host opencode --dry-run
python3 scripts/install.py --host opencode --profiles
python3 scripts/install.py --host omp --bundle fuzz-testing --bundle binary-execution
python3 scripts/install.py --host codex --skill modern-cpp --skill modern-python
```

The installer links complete skill directories into the host's discovery location, preserving scripts, templates and references. Keep the checkout at its installation location. It does not alter model/API configuration or install MCP endpoints. Restart the host or reload its skills after installation.

| Host | Default skill destination | Notes |
|---|---|---|
| Codex | `~/.codex/skills` | Respects `CODEX_HOME`; standalone skills or native marketplace; `--profiles` adds native personalities |
| OpenCode | `~/.config/opencode/skills` | Respects `XDG_CONFIG_HOME`; profiles install only with `--profiles` |
| Oh My Pi | `~/.omp/agent/skills` | Native authored-skill location; profile-specific agent directories can use `PI_CODING_AGENT_DIR` |
| Claude Code | `~/.claude/skills` | Respects `CLAUDE_CONFIG_DIR`; standalone skills or native marketplace |

The host-specific spec-to-code-compliance workflow is installed only for Claude; the other 148 skills use directory discovery. Its upstream Workflow/Task requirements still need a compatible Claude environment.

### Hosting platform selection

Both GitHub and GitLab workflows are included by default. To keep only the platform-specific instructions you need:

```sh
python3 scripts/install.py --host opencode --forge gitlab
python3 scripts/install.py --host codex --forge github
python3 scripts/install.py --host omp --forge both
```

`--forge none` omits both platform bundles. General Git/build/testing workflows are unaffected. Existing installations and external plugin sources remain intact; incompatible explicit skill/bundle requests produce an error. Correct routing remains useful when both platforms are installed.

### Marketplace installation

Claude Code:

```text
/plugin marketplace add yossizap/skills
/plugin install engineering-methods@engineering-profiles
```

Codex:

```sh
codex plugin marketplace add yossizap/skills
codex plugin add engineering-methods@engineering-profiles
```

Choose marketplace installation or directory installation for the same skill set to avoid unnecessary duplicates. Marketplace namespaces and command syntax are host-defined.

### Conflicts and updates

The default is **skip existing destinations**. To inspect and intentionally replace a conflicting skill:

```sh
python3 scripts/inspect-conflicts.py --project /path/to/project
python3 scripts/install.py --host opencode --skill modern-cpp --conflict replace --dry-run
python3 scripts/install.py --host opencode --skill modern-cpp --conflict replace
```

Replacement moves the original into `~/.local/state/engineering-skills/backups/` and writes an installation record. Restore using the printed record path:

```sh
python3 scripts/restore-install.py /path/to/install.json --dry-run
python3 scripts/restore-install.py /path/to/install.json
```

Restore preserves destinations changed after installation. `--conflict error` fails the entire preflight before writing anything. Repeating an installation of the same source is a no-op. Built-ins and plugin caches are never removed.

OpenCode's explicit `skills` config entries override automatically discovered paths. If an existing explicit path wins, append the desired bundle directory to that array. OMP authored native skills outrank its ordinary plugin/provider skills; explicit custom directories can outrank native skills. Its current loader retains differing variants under namespaced names. Project-local or custom sources can change the result, so inspect the host's loaded registry. See [compatibility and conflicts](docs/compatibility.md).

### Shared routing guidance

With the full collection installed, preview and install a short instruction block. Use a single host name to limit the scope. This is separate from installing skill folders so existing global instructions stay under your control.

```sh
python3 scripts/install-routing.py --host all --dry-run
python3 scripts/install-routing.py --host all
```

The installer preserves surrounding text, backs up changed files under `~/.local/state/engineering-skills/routing` and refuses symlinks or ambiguous markers. Rerun to refresh the block or append `--remove` to remove only that block. Start a fresh session to load changed instructions.

Update the retained checkout with Git, then rerun the local installer to add new skills. Most symlinks immediately reflect edits. For five Claude skills with native invocation controls, the installer renders a local view under `~/.local/state/engineering-skills/claude` and links the original resources. After updating, preview `--host claude --dry-run` and use `--conflict replace` for the affected skills to refresh those views with a backup. Direct marketplace installs use portable metadata and omit these Claude-specific hints and effort overrides. The curl bootstrap refuses to overwrite an existing checkout; use `--checkout /path/to/skills` when invoking it again.

## Available bundles

| Bundle | Purpose | Skills |
|---|---|---|
| [kernel-engineering](plugins/kernel-engineering/README.md) | CPU, DSP and embedded CUDA code generation, optimization and pipeline profiling. | 3 |
| [protocol-validation](plugins/protocol-validation/README.md) | Wire formats, sample continuity, units, standards and scoped formal requirements. | 9 |
| [measurement-views](plugins/measurement-views/README.md) | Scientific plots and instrument views with traceable capture identity, units and live/replay state. | 1 |
| [yocto-builds](plugins/yocto-builds/README.md) | Yocto metadata selection, build-failure diagnosis and build-to-image traceability. | 2 |
| [fuzz-testing](plugins/fuzz-testing/README.md) | C/C++ and Python fuzzing, harnesses, structured-input dictionaries and coverage obstacles. | 7 |
| [gitlab-workflows](plugins/gitlab-workflows/README.md) | GitLab issues, merge requests and CI/CD through the official glab workflow. | 1 |
| [cuda-diagnostics](plugins/cuda-diagnostics/README.md) | CUDA correctness diagnosis with NVIDIA Compute Sanitizer. | 1 |
| [cuda-porting](plugins/cuda-porting/README.md) | CPU-to-GPU porting and version-aware CUDA Python kernel interoperability. | 2 |
| [spec-to-code-compliance](plugins/spec-to-code-compliance/README.md) | Implementation comparison against the documentation that specifies it. | 1 |
| [qemu-modeling](plugins/qemu-modeling/README.md) | QEMU register contracts, peripheral/board models, TCG, build, debugging and verification. | 11 |
| [cpu-performance](plugins/cpu-performance/README.md) | CPU profiling, C++ parallelism and numerical backend analysis. | 8 |
| [llm-kernels](plugins/llm-kernels/README.md) | CPU and CUDA kernels for the selected Hugging Face kernel ecosystem. | 2 |
| [formal-modeling](plugins/formal-modeling/README.md) | TLA+/TLC, bounded C/C++ checks, LLVM symbolic execution and relational models. | 4 |
| [diagram-authoring](plugins/diagram-authoring/README.md) | Editable draw.io diagrams and draw.io-to-Visio conversion. | 2 |
| [binary-execution](plugins/binary-execution/README.md) | Binary emulation, REA/Ghidra analysis, Wine execution, angr, DWARF and native debugging. | 6 |
| [pcb-engineering](plugins/pcb-engineering/README.md) | PCB floorplanning, schematic readability, mechanical fit and routing verification. | 4 |
| [engineering-methods](plugins/engineering-methods/README.md) | Project navigation, design, contracts, review, verification, language tooling and focused debugging. | 22 |
| [knowledge-retention](plugins/knowledge-retention/README.md) | Skill creation and extraction, verified lessons and maintained technical documentation. | 5 |
| [office-artifacts](plugins/office-artifacts/README.md) | Word documents, spreadsheets, presentations, OpenSlides and reusable artifact themes. | 5 |
| [artifact-review](plugins/artifact-review/README.md) | PDFs, notebooks, browser automation and screenshots. | 4 |
| [visual-design](plugins/visual-design/README.md) | Data-chart authoring, intentional interface design and design critique. | 3 |
| [fpga-optimization](plugins/fpga-optimization/README.md) | Offline ISE/Vivado builds, resource optimization and timing closure. | 4 |
| [tool-workflows](plugins/tool-workflows/README.md) | Stateful tool operations, MCP/CLI development and hardware qualification. | 7 |
| [fpga-verification](plugins/fpga-verification/README.md) | RTL simulation, stream contracts, exact arithmetic, CDC and host/FPGA integration. | 8 |
| [fpga-synthesis](plugins/fpga-synthesis/README.md) | Yosys synthesis, SymbiYosys tasks and sv2v translation. | 3 |
| [fpga-soc](plugins/fpga-soc/README.md) | Migen gateware and official LiteX build, bring-up, CSR and LiteScope workflows. | 6 |
| [static-analysis](plugins/static-analysis/README.md) | Targeted CodeQL/Semgrep analysis and SARIF processing. | 3 |
| [github-workflows](plugins/github-workflows/README.md) | GitHub Actions failure diagnosis and PR review-comment workflows through gh. | 2 |
| [data-analysis](plugins/data-analysis/README.md) | Engineering statistics and evidence-aware analysis review. | 3 |
| [jetson-workflows](plugins/jetson-workflows/README.md) | Jetson runtime diagnostics, codec pipelines and image clock policy. | 8 |
| [spatial-authoring](plugins/spatial-authoring/README.md) | Editable Blender assets and verified 3D assembly, connector and interaction contracts. | 2 |

## Usage

Describe the task to the host, such as diagnosing a build, reviewing a diff or writing a presentation. You can also name a skill directly, as in “Use modern-cpp to check this target's language and tooling choices without changing its ABI.”

[The catalog](CATALOG.md) links every skill. [Task routing](docs/routing.md) distinguishes overlapping workflows, native artifact providers and optional external references. [Current personalities](profiles/current/README.md) includes seven native OpenCode profiles: orchestrator, builder, planner, designer, researcher, reviewer and reverse-engineer. Orchestrator delegates substantive work and reviews results. [Native Codex profiles](profiles/codex/README.md) provide the same seven roles, selectable with `codex -p engineering-orchestrator` and the other role names. Codex agents inherit parent-session permissions; the OpenCode tool allowlist is not claimed as an equivalent Codex enforcement mechanism.

### Chinese engineering cues

The seven [role openings](docs/design-philosophy.md#paired-role-openings) pair two short passages. Each skill opens with one saying in pinyin and Hanzi. The next paragraph gives a concrete instruction in English. For example, *Shí shì qiú shì* (实事求是) asks the reader of a trace to tie each explanation to a measured interval.

[Design philosophy](docs/design-philosophy.md) explains the sources and how to match each passage to a decision. The [four-way comparison](evaluations/cues/README.md) separates decision accuracy, formatting and prompt cost. [Shared guidance](profiles/shared/chinese-engineering-principles.md) preserves the role interpretations.

### Review workflows

| Example request | Entry point |
|---|---|
| “Am I ready to push this branch? Leave it unchanged.” | [Prepare for push](plugins/engineering-methods/skills/prepare-for-push/SKILL.md) compares the outgoing changes and reports test coverage. |
| “Review MR !42 and draft any new inline findings locally.” | [Review a change](plugins/engineering-methods/skills/review-software-change/SKILL.md) uses [glab](plugins/gitlab-workflows/skills/glab/SKILL.md) for GitLab context. |
| “Which review comments recur in merged changes? Propose a guide for this component.” | [Derive review guidelines](plugins/knowledge-retention/skills/derive-review-guidelines/SKILL.md) collects GitLab or GitHub evidence for review against current code. |

History collection is a separate task. Ordinary reviews consult the relevant maintained guidance. Installing these skills leaves Git hooks and CI configuration unchanged.

## Repository layout

The [Trail of Bits marketplace](https://github.com/trailofbits/skills) provides the bundle structure. A bundle README helps people choose a workflow. The skill's name and description help agents make the same choice. Keep the procedure in `SKILL.md` and load longer references only when needed.

This collection adds `SOURCE.md` alongside each skill for provenance and adaptation notes. See [an example](plugins/engineering-methods/skills/organize-agent-ready-repository/SOURCE.md) and [the research behind the documentation choices](docs/repository-layout-trial.md#which-practices-transfer).

```text
.claude-plugin/marketplace.json
plugins/<bundle>/
  .claude-plugin/plugin.json
  README.md
  skills/<skill>/
    SKILL.md
    SOURCE.md
    references/, scripts/, assets/   # where useful
profiles/current/agents/             # native OpenCode personalities
scripts/                            # installer and validation
skills/                             # compatibility symlinks
```

## Offline references and integrations

An offline documentation corpus is separate from the default skills install. Use normal upstream GitHub URLs; the same URLs resolve to a GitHub mirror inside a disconnected network. Reuse an available checkout and its correct branch/version; do not install another Yocto or Arm checkout with these skills. For manuals without a source repository, use the edition-matched publisher reference already available in the environment. See [reference routing](docs/reference-sources.md). No personal project repositories are dependencies.

The existing development corpus remains an independently versioned local `reference-library/`, outside this source repository. Nothing in the default installer deletes it or downloads it. Third-party reference documents retain their publisher terms.

[REA and Ghidra setup](integrations/reversing/README.md) supports all four hosts, with dedicated reversing-session launchers for Codex/OpenCode; [angr integration](integrations/angr/README.md) remains available. Account-backed GitHub/GitLab/Atlassian services, browsers and target toolchains need their own installation/configuration. A bundled skill does not mean its external runtime has been exercised on every host.

## Validation

For optional [offline prose checks](plugins/knowledge-retention/skills/maintain-technical-docs/vale/README.md), run `python3 skills/maintain-technical-docs/scripts/check_prose.py README.md` with a local Vale installation. Suggestions never gate a commit or push. See the [paired editing trial](evaluations/prose/README.md) for examples, controls and measured results.

```sh
python3 scripts/validate-skills.py
python3 -m unittest discover -s tests -v
```

CI is configured to validate package structure and installer behavior on Linux and macOS. Local checks cover a fresh checkout, all four installation destinations and Codex native marketplace import. Host discovery and specialized tool outcomes must still be checked in the target environment.

## Sources and license

[ATTRIBUTIONS.md](ATTRIBUTIONS.md) identifies upstream repositories. Each skill's `SOURCE.md` records origins and adaptations, with upstream license/NOTICE files retained. Custom workflows are described through their reusable purpose rather than personal repository names. Selection or redistribution does not imply upstream endorsement.

Original instructional content is **CC BY-SA 4.0**, matching Trail of Bits' documentation convention. Original software in this collection, including `install.sh`, the installer, tests, evaluation scripts and locally authored skill helpers, is **Apache-2.0**. Original evaluation fixtures and commentary use **CC BY-SA 4.0**. Imported content retains its own license; those exceptions take precedence over the root license. See [LICENSE](LICENSE) and [scripts/LICENSE](scripts/LICENSE).

To contribute, keep each skill focused, preserve attribution and run the checks above. Report a concrete defect with its trigger and affected host. For sensitive reports, see [SECURITY.md](SECURITY.md).

### Reversing tools with any personality

Install personalities and commands with `python3 scripts/install.py --host codex --host opencode --profiles`. Run `codex-reverse` or `opencode-reverse` to enable REA/Ghidra for the session while preserving the chosen/default personality. OpenCode Shift+Tab continues to cycle selectable agents. `reverse-tools --host codex` (or `--host opencode`) is an equivalent generic command.

Use `reverse-engineer` when you also want the specialized persona. Native host arguments are forwarded, for example `codex-reverse -p engineering-builder -C /path/to/project`. Switching personas inside a chat is separate from attaching MCP servers; start with a tools command when those servers are needed.
