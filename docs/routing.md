# Task routing

Choose the smallest workflow that adds something to the actual task. Names/descriptions are discovery metadata; skill bodies and supporting references are loaded when needed. Do not load a topic bundle as a checklist or combine every adjacent review process. The complete collection remains available.

The [short host instructions](../profiles/shared/routing.md) cover frequent collisions before a skill is loaded. This page gives the detailed fallback. Preserve explicit user choices. If the preferred skill is unavailable, follow the maintained project procedure or use the relevant tool directly.

## Decide by the deliverable

| Same topic | First decision |
|---|---|
| PCB | Placement → `plan-pcb-floorplan`. Assembly → `review-pcb-mechanical-fit`. Circuit drawing → `review-schematic-readability`. Routed copper → `verify-pcb-routing-evidence`. |
| Numbers | Size a resource with `estimate-resource-budget`. Check physical units with `dimensional-analysis`. Establish tolerance with `design-numerical-experiment`. Compare exact fixed-point outputs with `bit-exact-verification`. |
| Evidence | Plan or acquire trials with `run-reproducible-benchmark`. Infer an effect from collected observations with `statistical-analysis`. Check someone else's conclusions with `validate-data`. |
| A stalled worker | Attach or read a core with `debug-native-process`. Explain a lock or scheduling dependency with `diagnose-native-concurrency`. Inspect the wider timeline with `analyze-system-traces`. |
| Verification | Run regression checks with `verify-software-change`. Select a proof technique with `validate-formal-property`. Check normative clauses with `validate-standard`. |
| A recurring procedure | Author from a documented process with `create-agent-skill`. Extract a proven session procedure with `skill-extractor`. Retain a smaller lesson with `ce-compound`. |
| A technical diagram | Follow the existing generator with `maintain-technical-docs`. Choose `drawio` when the deliverable itself is an editable Draw.io artifact. |

## Development, diagnosis and evidence

| Task | Start with | Add only when needed |
|---|---|---|
| Organize repository entry points and task guidance | organize-agent-ready-repository | maintain-technical-docs for ongoing upkeep |
| Find the maintained owner/build flow | navigate-project | Owning repository's guidance and existing scripts |
| Repeated cross-file source or symbol queries over a large repository | build-project-index | Confirm revision, indexed language coverage and refresh before using relation results |
| Same revision alternates between pass and fail | diagnose-flaky-tests | bisect-regression once a stable classifier exists |
| Known good and bad revisions | bisect-regression | run-reproducible-benchmark for noisy metrics |
| Slow clean or incremental builds | optimize-build-time | diagnose-cmake-linking for incorrect selection |
| C/C++ binary consumers across releases | evolve-software-contracts | [ABI checks](../plugins/engineering-methods/skills/evolve-software-contracts/references/check-cpp-abi.md) |
| GitLab pipeline rules and missing jobs | glab | [CI graph validation](../plugins/gitlab-workflows/skills/glab/references/validate-gitlab-ci.md) |
| Unexplained failure | systematic-debugging | A tool-specific debugger, QEMU or CUDA diagnostic path |
| Native crash/hang | debug-native-process | dwarf-expert for debug metadata; binary tools for unavailable/misbehaving artifacts |
| Known bug variants | variant-analysis | Scoped rule/query work when it answers the known root cause |
| Multi-module change plan | plan-software-change | Owning contracts and verification paths |
| Compare agent instructions, skills or repository layouts | run-reproducible-benchmark | [Agent evaluation guide](../plugins/engineering-methods/skills/run-reproducible-benchmark/references/agent-evaluations.md) and [layout trial](repository-layout-trial.md) |
| Resource or capacity sizing | estimate-resource-budget | Target measurements and run-reproducible-benchmark when execution is requested |
| Draft a commit subject or clean up commits | prepare-for-push | [Reword or squash](../plugins/engineering-methods/skills/prepare-for-push/references/edit-history.md) only on request |
| Edit prose, docstrings or comments | maintain-technical-docs | Caller-visible behavior and rationale |
| Prepare a branch for push or MR submission | prepare-for-push | Existing checks and advisory diff review. Publishing is separate. |
| Review a GitLab MR | review-software-change | glab for the MR revision, discussions, CI evidence and inline drafts |
| Derive review guidance from past MRs or PRs | derive-review-guidelines | Use the corresponding forge CLI or offline exports only when building or refreshing guidance. |
| Change review | review-software-change | Relevant contract/caller evidence; a targeted static scan when requested or justified |
| Factory acceptance procedures, qualification matrices and reports | maintain-acceptance-tests | verify-software-change for regression selection; operate-hardware-lab for equipment |
| Runnable SDK examples and walkthroughs | author-api-examples | jupyter-notebook for one notebook; maintain-technical-docs for reference prose |
| Regression verification | verify-software-change | Property tests, mutation testing, fuzzing or formal checks when they address a real gap |
| Domain-wide invariants | property-based-testing | A meaningful generator/oracle, not just random inputs |
| Coverage-guided fuzzing | harness-writing, then the selected fuzzer | coverage-analysis, fuzzing-dictionary or fuzzing-obstacles for the observed bottleneck |
| Proof/model question | validate-formal-property | CBMC, KLEE, Alloy, TLA+ or SBY matched to the property and its limits |

Ordinary C/C++/Python work does not acquire a security audit, proof campaign or fuzzing campaign merely because those capabilities are installed. Specialist workflows remain useful for the tasks that call for them.

## Performance and GPU work

| Task | Owner |
|---|---|
| Numerical correctness, DSP oracle and error budget | design-numerical-experiment |
| Trace timeline and scheduling across processes | analyze-system-traces |
| Data race, deadlock or contention | diagnose-native-concurrency |
| Retained heap or increasing RSS | diagnose-memory-growth |
| Application throughput, loss and jitter across endpoints | analyze-network-performance |
| Existing perf recording or a requested Linux capture | linux-perf; read only the relevant capture/report procedure |
| PTS workload | The existing [Phoronix Test Suite](https://github.com/phoronix-test-suite/phoronix-test-suite) runner/profile, then perf for the chosen capture. No separate PTS skill is required. |
| Measured/requested x86 source performance pattern | performance-patterns |
| Compiled CPU/DSP/Arm/x86/CUDA codegen hypothesis | inspect-kernel-codegen |
| End-to-end queue/stream latency or throughput | profile-stream-pipeline |
| Embedded/Jetson CUDA optimization | optimize-embedded-cuda, with the actual toolkit/architecture |
| CUDA correctness failure | compute-sanitizer-diagnose-cuda-bugs |
| Application-level CPU-to-GPU port | nsight-port-cpu-to-gpu; the selected flavor only |
| Hugging Face kernel-builder CPU/CUDA integration | cpu-kernels / cuda-kernels; their ABI3, binding and trial-management rules apply within that ecosystem |

Use the project's numerical acceptance contract and matched workload. Template tolerances, ISA choices and benchmark harnesses do not replace it. An existing recording does not require a new environment or a rebuild just to analyze it.

## Documents, visuals and interfaces

Choose one supported artifact implementation. A native host artifact workflow can own the operation where it is available; the portable docx/pptx/xlsx/pdf folders cover other hosts and explicit format/package work. Do not load both implementations by default or call an unavailable private artifact API.

| Deliverable | Owner |
|---|---|
| DOCX/DOTX | Native document artifact workflow, or portable docx |
| PPTX/POTX | Native presentation artifact workflow, or portable pptx |
| Native OpenSlides deck/TSX | openslides |
| Spreadsheet workbook | Native spreadsheet artifact workflow, or portable xlsx |
| PDF extraction/layout/export | Native PDF artifact workflow, or portable pdf |
| Editable Draw.io diagram / Visio conversion | drawio / drawio-to-visio |
| Plain Mermaid diagram | Preserve the requested Mermaid source; no Draw.io conversion is required |
| Matplotlib/Plotly scientific/data chart | create-viz; retain data, units and an appropriate encoding |
| Statistical inference or experiment interpretation | statistical-analysis |
| Review an existing numerical claim | validate-data |
| Instrument/live-stream view | review-measurement-view |
| Product flow and operational usability | design-product-workflow |
| Visual direction within an actual brief | frontend-design; preserve established branding/density and avoid invented client history |

## Tool interfaces

- Choose between a CLI, skill and server with [mcp-builder’s interface guide](../plugins/tool-workflows/skills/mcp-builder/reference/interface-choice.md). Check the existing command first.
- Build a server or reduce tool context with `mcp-builder`. Build a command with `cli-creator`. Teach a recurring procedure with `create-agent-skill`.
- Use `package-offline-tool` to deliver an installable offline bundle. Use `create-mcp-app` only for an interactive view embedded in an MCP host. A regular web page belongs with `frontend-design`.
- Use `execute-stateful-tools` when the task is to operate an existing service. Use `run-reproducible-benchmark` to compare measured alternatives.

## Hosting platforms

Use the actual repository remote and requested operation. Local Git work requires neither service workflow. Choose gh-fix-ci / gh-address-comments for their GitHub Actions/review tasks, and glab for GitLab CLI issues/MRs/CI. A configured MCP/API interface can be used directly without first loading a CLI catalog.

`install.py --forge github`, `--forge gitlab`, `--forge both` (default), or `--forge none` selects platform-specific workflow folders. This is an optional catalog preference, not a prerequisite for correct routing. Other development skills remain selected normally. The flag does not remove prior installations or override another host/plugin's discovery sources. An incompatible explicit `--skill`/`--bundle` selection fails before writing rather than silently disappearing.

## Knowledge retention and reverse engineering

- **ce-compound:** retain the cheapest durable result of a verified lesson. Use extended session-history/corpus/pack maintenance only when the task requests it. A missing `ce-setup` tool is not a blocker.
- **create-agent-skill** designs a skill from a requested capability, requirements or examples. Check existing coverage first.
- **skill-extractor** distills a verified lesson from completed work. Use it when the session itself supplies the procedure. Choose one authoring workflow per task.
- **REA:** shipped binary/package or requested runtime evidence. Its detailed format-specific guide is available on demand; ordinary source navigation does not require REA setup/doctor.
- **Ghidra/angr/emulation:** choose the tool whose observable/modelled evidence answers the binary question. Treat reconstructed types, decompiler output and symbolic models according to their actual limits.

The Chinese/pinyin opinion cues remain short reminders. The complete historical cultural guidance is reference material, not a required read before every task.
