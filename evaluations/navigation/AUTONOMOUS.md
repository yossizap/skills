# Do full skills help when assistants can use tools?

Both Codex configurations solved all six tasks with and without a skill. The clearest difference in Qwen was finding the relevant source. It read the burst threshold and decimator logic only with the skills, yet neither task passed. These results provide little reason to load a skill automatically on every request.

| Assistant | Exact passes, role → skill | Tasks with source evidence | Total token change | Uncached input plus output change |
|---|---:|---:|---:|---:|
| GPT-5.6 Sol low | 6 → 6 | 6 → 6 | −12.0% | +12.6% |
| GPT-6.3 Astra Ultra | 6 → 6 | 6 → 6 | −2.5% | +10.5% |
| Qwen3.5 9B Q4_K_M | 1 → 0 | 3 → 5 | +14.7% | Unavailable |

The [36 saved trials](implementation/autonomous.json) include six task pairs per assistant. Both Codex configurations ran passing public tests on all three coding tasks in both conditions. The independent grader also matched all 768 fanout edges and 2,048 decimator edges on each submission. Sol used 23 → 21 recorded tool events and Astra 27 → 25. Cached input accounts for most of the apparent token savings. A single pair per task cannot establish the typical cost or a quality gain at this ceiling.

Qwen found the threshold comparison but returned 12 as the admission threshold instead of 4,096. In the thumbnail review, adding the skill changed a correct BoxFilter prediction to an incorrect one. Both binary attempts invoked objdump and missed the expected results. The object task tests two short functions. It does not exercise Ghidra, REA or firmware-scale investigation.

### Where the tooling changed the result

The initial Qwen write action allowed a second action such as `test` or `finish` to land at the bottom of a Python file. This broke a correct assisted packet counter. The [separate follow-up](implementation/autonomous-framed.json) accepts only an indented body after the function header. With that boundary the assisted counter matched all nine hidden packets. The unassisted version counted one for each packet end and matched three. Neither harder task passed. The assisted decimator matched only 2 of 2,048 cycles. The follow-up used 14.2% more total tokens with the skill. This follow-up used the same tasks after seeing the failures. Treat it as a diagnostic for the local interface.

Pilot rows are excluded. We limited the local write action to function code without comments after observing stalled generation during setup. After adding support for explicit directory search scopes, we repeated both main conditions for the affected Qwen tasks (ingress, thumbnail and decimation). Raw temporary paths are removed from archived citations. Saving an edit now resets the duplicate guard for tests and solution reads. We replayed recorded Qwen actions in fresh workspaces and resumed inference where a tool result diverged from the original trace. Qwen wall times are omitted. Overlapping collection makes Codex times unsuitable for comparison.

## Protocol

Six tasks, one fresh workspace per trial, two conditions per assistant. Each pair gets the same revised persona, user task and staged files. The skill condition also receives the entire relevant skill body. The order alternates by task. This isolates supplied guidance within each assistant. Both conditions share the framing changes, so these trials cannot estimate the independent effect of the new builder instructions or automatic skill discovery.

| Task | Role and skill | Acceptance check |
|---|---|---|
| Add packet lengths to a transfer counter | Builder, axi-stream-verification | Nine completed packets with stalls, incomplete tail and back-to-back boundaries |
| Find the FX3 ingress thresholds and FIFO parameters | Researcher, navigate-project | Four predictions at MTU 12 |
| Model an atomic broadcaster and two FIFOs | Builder, axi-stream-verification | All five values at every one of 768 edges |
| Recover arithmetic from an x86-64 object | Reverse engineer, reverse-engineer-anything | Eight signed results from two functions |
| Model the UHD CIC decimator | Builder, bit-exact-verification | Three values at each of 2,048 cycles |
| Review ImageMagick thumbnail resizing | Reviewer, review-software-change | Four predictions about filter selection and output depth |

The [runner](autonomous.py) copies HDL sources from the staged UHD library or C sources and headers from MagickCore. The object task assembles two [original functions](effect_probes.py) without source in the trial directory. The feature task starts with a short working counter. No solution, hidden vectors or project-specific skills are staged. For code, an agent may run the visible check, edit and retry. After the session the independent [grader](grade_code.py) tests the submitted function against hidden inputs in a read-only, offline container. Factual answers must return the requested integer array in order. These scores measure observable results. They leave style, long-term maintainability and completeness of explanations ungraded.

The [report](autonomous_report.py) records a source hit when a tool returns a discriminating expression from the implementation or a relevant instruction in the disassembly. Listing a filename is insufficient. A source hit does not prove the assistant understood the expression. We count a public pass only when the test command runs and the success marker appears on its own line, or when the local test tool reports success. Opening the test file does not count. The public archive keeps tool types and evidence flags. Raw command logs remain local.

### Harnesses and costs

- Codex CLI 0.177.4 ran GPT-5.6 Sol low and GPT-6.3 Astra Ultra in ephemeral sessions with temporary homes, disabled web search and native tools. Coding trials used workspace-write, the other tasks used read-only. Each invocation had a 20-minute watchdog. The assistants chose their own commands, edits and checks.
- [Qwen3.5 9B Q4_K_M](implementation/models.json) used the [local loop](autonomous_local.py) and a 65,536-token slot. It can list, search with ripgrep, read, disassemble with objdump, replace a Python function and run its public tests through Docker. Each response selects one action. The loop allows 16 decisions including the final answer, and blocks an identical request after two executions. File reads and search results are bounded. Code generation specifies the function header and excludes comments. The final response uses a single line. The [repetition check](effect.py) applies during generation.
- Initial local pilots revealed that quoted searches and searches without explicit paths could miss files. We corrected these before scoring the full local pairs. A separate follow-up restricts the write grammar to indented function bodies so a later tool name cannot become a Python statement. It changes no task, skill or expected result.
- Compare conditions within a harness. Across assistants the tools, context handling and reasoning settings differ. One observation per cell provides a diagnostic, not a speed estimate. Local jobs shared a server during part of collection. Total tokens sum all request inputs and outputs over all turns. Codex reports cached inputs, so the report also subtracts those from the total. Neither metric calculates a provider bill.

## Replay and collection

From this directory, replay saved grades offline. Add `--image "$IMAGE"` to execute the archived code again in the [grading image](implementation/README.md).

```sh
python3.11 autonomous_report.py
python3.11 autonomous_report.py --framed
```

For new runs, [stage the public sources](README.md) and set up the grader first. Use a fresh directory for each experiment. Existing trial JSON files are skipped. Run the following Codex commands only with an authenticated CLI and available model access. Both consume account usage. The local runner requires GNU objdump, ripgrep, a compiler with x86-64 assembly support, Docker and the Qwen server configuration from [the matched comparison](implementation/EFFECT.md). Use the alias qwen9.

```sh
python3.11 autonomous.py "$work/source" "$work/tools" gpt-5.6-sol --image "$IMAGE"
python3.11 autonomous.py "$work/source" "$work/tools" gpt-6.3-astra --image "$IMAGE"
python3.11 autonomous.py "$work/source" "$work/tools" qwen9 --image "$IMAGE"
python3.11 autonomous_report.py --trials "$work/tools"
python3.11 autonomous.py "$work/source" "$work/framed" qwen9 --image "$IMAGE" --framed
python3.11 autonomous_report.py --trials "$work/framed" --framed
```
