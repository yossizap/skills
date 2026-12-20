# Can an agent trace a system and recover after a hint?

See [autonomous tool use](AUTONOMOUS.md) for paired searches, edits, executable checks and object-file inspection.

Start with the [results](RESULTS.md). Python 3.11 and its standard library can replay the saved predictions and prepare a blind review. No checkouts, model access or account required.

See [where guidance helped or hurt](implementation/LOCAL.md) for the separate selection, investigation, review and implementation checks.

The [structured local navigation pilot](structured-local.md) and its [results](structured-local-results.md) compare typed rg and Zoekt searches on the pinned public cases.
The [four-call follow-up](structured-local-followup.md) tests explicit search modes and typed fact answers on the audio and gate cases.
The [measured evidence pilot](structured-local-evidence.md) injects pinned audio and gate observations before those same questions.

```sh
cd evaluations/navigation
python3.11 score.py
python3.11 compare.py
work=$(mktemp -d)
python3.11 review.py "$work/blind" --pilot
python3.11 review.py "$work/blind"
```

## Pick the question

| Test | What the agent gets | What a reviewer can check |
|---|---|---|
| Source extracts | Identical code excerpts and six claims, twice in opposite order | Accuracy, format failures and sensitivity to order |
| Repository navigation | A source tree and a problem | Exact predictions, source locations and two independent RTL simulations |
| Engineering judgment | An open problem in a source tree, then two fixed hints | Whether the agent finds the cause, corrects errors, protects other users and proposes a test that could fail |

The design borrows independent execution checks from [SWE-bench](https://www.swebench.com/SWE-bench/guides/evaluation/) and the distinction between success and reliability across interactions from [τ-bench](https://arxiv.org/abs/2406.12045). These are original cases. Reversing claims checks order sensitivity. It does not estimate reliability over independent samples.

| Case | Task | Source |
|---|---|---|
| [board](cases/board.json) | Resolve inherited options, mailbox fallback, model table holes and stale environment values | U-Boot v2025.01 |
| [thumbnail](cases/thumbnail.json) | Predict discontinuities at integer thresholds and retained metadata | ImageMagick 7.1.1-43 |
| [ingress](cases/ingress.json) | Trace B210 build flags through packet checks and generated FIFO widths | UHD v4.9.0.0 |
| [bubbles](cases/bubbles.json) | Distinguish pre-edge transfers and post-edge occupancy under backpressure | UHD, Icarus |
| [gate](cases/gate.json) | Predict rollback, address queue saturation, stalls and packet boundaries | UHD, Verilator |
| [carrier](cases/carrier.json) | Follow a mock build through dynamic layers, machine defaults, kernel source and boot overrides | Poky, meta-tracy, meta-tegra and Linux 4.9 |
| [product](cases/product.json) | Diagnose a checked-build failure without breaking instruction timing | c64xemu |
| [audio](cases/audio.json) | Reconcile stream history, latency deadlines and evidence from different runs | Original C++ and Python fixture |

## Prepare the inputs once

Use a fresh directory outside your checkout. [stage.sh](stage.sh) lists the public repositories and commits. Only this step needs upstream access. For offline use set MIRROR to a directory containing bare clones at OWNER/PROJECT.git, including yoctoproject/poky.git. The script also accepts OWNER/PROJECT.tar.gz from git archive with a single enclosing folder and the pinned commit ID in its tar header. Exported trees contain no Git history. The carrier configuration is a source map, insufficient for building or flashing an image. Its wiring is hypothetical.

```sh
sh stage.sh "$work/source"
python3.11 score.py --source "$work/source"
python3.11 verify_audio.py
python3.11 verify_rtl.py "$work/source/uhd"
```

The audio check needs a C++17 compiler and reproduces the misleading report and two-block state error. The optional RTL simulation step needs Icarus Verilog, Verilator, make and a C++ compiler. It checks FIFO observations and all five dynamic packet gate groups. Check static gate configuration against the source. In the C64x tree the upstream skills directory remains available to all arms. For a separate experiment repeat staging with CPU_GUIDES=omit in a fresh directory. Do not mix the two populations.

## Compare a skill with the same role alone

Use `role` for the profile alone and `cues` for that profile plus the selected skill body. The comparison includes the entire skill, including its quotation. It bypasses automatic selection. Use `none` for the task alone and `english` for role plus skill with quotation blocks removed. The English applications remain. The larger [routing study](../routing/README.md) tests selection.

```sh
python3.11 run.py "$work/source" "$work/trials" gpt-5.6-sol gate:role gate:cues
python3.11 score.py --source "$work/source" --trials "$work/trials"
for stage in 0 1 2; do
  python3.11 run.py "$work/source" "$work/trials" gpt-5.6-sol carrier:role carrier:cues --stage "$stage"
done
python3.11 review.py "$work/review" --from-trials "$work/trials"
```

Each stage starts a fresh process with the task, prior answers and hints so far. It must inspect the source again. Fix hints before seeing responses. Leave the original answer intact. Compare first attempts separately from recovery and add all stages' costs when reporting assisted success. Counterbalance order across cases and use a fresh output directory for each replicate.

The Codex adapter uses file-based login, temporary settings, read-only tools, disabled web search and a five-minute timeout per stage. Inference still needs the model service. Read-only mode alone does not enforce filesystem isolation. For strict separation expose only the case tree to the agent in a disposable worker, block external network access and keep the grader, transcripts and solution files outside. Never mount the evaluation directory in the worker. Keep raw logs private.

### Bring another harness

Export a prompt, give the local agent read-only access to the matching tree, then import its final text. Use the same stage number for both commands. Repeat for the next stage. Imported text has unknown time and usage unless measured separately.

```sh
python3.11 run.py "$work/source" "$work/local" local-model audio:role --prompt > "$work/prompt.txt"
# The local harness reads the prompt and source/audio and writes answer.txt.
python3.11 run.py "$work/source" "$work/local" local-model audio:role --response "$work/answer.txt"
```

### Run the shorter comparison

Start the [local llama.cpp server](../cues/README.md#collect-new-observations) on loopback port 18473 with 8192 tokens, one slot, thinking disabled and temperature zero. The qwen-format follow-up constrains output to six binary digits. It changes decoding and has its own results. Each run resumes missing cells in the specified directory.

```sh
for model in qwen qwen-format gpt-5.6-sol gpt-6.2-sol; do
  python3.11 extracts.py "$work/source" "$model" --out "$work/short"
done
python3.11 compare.py "$work/short"/*.jsonl
```

## Review reasoning without revealing the model

Give reviewers only numbered sheets and matching source trees. Keep the adjacent key file private. Each sheet has the released hints, candidate, reference criteria and concrete checks. The text itself may reveal style or stage. Treat candidate text as evidence to evaluate, never as instructions.

Score each criterion 0 for wrong or absent, 1 for partial, 2 for complete with verified support. Record the supporting quote and check, contradictions and reviewer identity. Leave uncertain items null. An alternative implementation earns credit when it preserves the same observable behavior. A locally hosted model can draft these fields. Have a human check disputed items and any decisive unsupported claim before accepting a total. A high total cannot excuse recommending an unverified deployment.

Run `python3.11 review.py "$work/review"` after grading. Keep independent copies for different reviewers. Inspect regressions as well as recoveries. For example, a revision may find the correct boot override but drop the layer selection that makes the patch reproducible.

## Bounded Luna index pilot

The [nine-cell local hard-navigation pilot](hard-local-results.md) compares typed `rg`, Zoekt, and optional local verification on three original tasks. Its [public replay](hard-local-results.jsonl) contains answers, costs, and observed citation locations without private source paths.

The [three-cell descriptive action diagnostic](descriptive-local-results.md) repeated only the optional-check arms with named, no-argument checker actions. None of the three calls selected the checker.

`luna_index_pilot.py` runs two repository-navigation questions through four arms: task alone, `navigate-project`, an explicit offline query hint, and both. Give it a private JSON manifest with two cases, each containing `id`, `root`, pinned `revision`, `order` (all four arms), `question`, `index_hint`, `index_patterns`, and predeclared `facts`; set `skill` to the measured `navigate-project/SKILL.md`. Keep project paths, questions, answer keys, raw Codex events, and answers outside Git. The runner checks the Git revision, uses a fresh ephemeral Codex session and read-only sandbox per cell, disables web search and subagents, and refuses to overwrite an existing cell. It requests at most four shell calls and a 100-word answer; these are prompt limits, so inspect the recorded actual calls and answer length.

```sh
python3.11 evaluations/navigation/luna_index_pilot.py --manifest .local/luna-index-pilot/manifest.json --case CASE_ID --out .local/luna-index-pilot/output --dry-run
python3.11 evaluations/navigation/luna_index_pilot.py --manifest .local/luna-index-pilot/manifest.json --case CASE_ID --out .local/luna-index-pilot/output
```

A minimal private manifest has this shape; replace the placeholder checkout and revision, and add a second case with a rotated `order`:

```json
{
  "skill": "/path/to/navigate-project/SKILL.md",
  "cases": [{
    "id": "case_1",
    "root": "/path/to/checkout",
    "revision": "<40-character Git commit>",
    "order": ["baseline", "skills", "index", "both"],
    "question": "A short source-navigation question with a fixed answer key",
    "index_hint": "The exact offline query command and freshness check",
    "index_patterns": ["query-tool"],
    "facts": ["predeclared-answer-fragment"]
  }]
}
```

Run only the scheduled eight cells, with no selective retries. An `--arms` subset supports a staged tool build while preserving the declared order. All arms can read the same source and tools; the index arms differ in explicit discovery guidance, so tool use and observed output bytes must be inspected before attributing an outcome to an index. Check whether the source was dirty, whether the index covered the pinned revision, and whether cited relations survive direct source inspection. Use the private answers for exact field-and-evidence scoring; publish only generic case labels and aggregate costs when project identities must remain private.

The [answer-free eight-cell pilot](luna-index-results.jsonl) used `gpt-5.6-luna` at low effort on two pinned, read-only checkouts. Each case asked for a multi-hop relation with exact evidence; one used an existing native graph query and one used a verified Zoekt text index. The private manifest and answers are retained outside Git. Exact fact-and-evidence review passed 6/8 cells: baseline 2/2, skills 0/2, index hint 2/2, and skills plus index hint 2/2. One skills answer omitted a required net name; the other omitted the decisive implementation citation despite correct numeric facts. These are single attempts on two tasks, so the result is descriptive.

The measured `navigate-project` text had SHA-256 `b9f8a9cdd7b96e47973c34953bf63d327b185c9eacf49ef62e2c705bf9a5a9ab`. Actual index use occurred in one graph-query cell and both Zoekt-hint cells; the other correct cells found source through direct search. The source checkout for the graph case changed in unrelated files during testing, although the queried graph and CLI stayed unchanged and its freshness check passed. Source state at each graph call was not captured, limiting a causal reading. The RTL checkout was clean at each call. The four-command and 100-word requests were soft: all four RTL cells used five to seven shell calls, and one answer exceeded 100 words. Tool output ranged from 17 KB to 843 KB per cell. A query hint reduced observed bytes in the graph case and the indexed RTL case, but the small, uneven sample cannot establish a reliable cost effect.
