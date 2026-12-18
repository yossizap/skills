# Local personality pilot

This is a small, matched comparison of role instruction text. It uses a local Qwen3.5-9B Q4_K_M GGUF (SHA-256 `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8`) through a CUDA llama.cpp server (reference runtime commit `4e97ac86ebe2c4cb8212d98d2641ad6768810896`). Record the exact model file hash and runtime version with each new run; `--model` is a run label and does not select server weights. Results from different weights or runtime settings are separate experiments.

## Protocol

The four arms are `current` (installed profile text), `compact` (the experimental files here), `no_quotes` (compact with its leading quote lines removed), and `no_role` (fixed guidance alone). The underlying task, prompt, role, and skill guidance stay fixed within each case. Quote effects can be interpreted only from paired `compact` versus `no_quotes` cells. The twelve selected architecture, writing, routing, and navigation cases reuse existing evaluation tasks. `--code` adds the `sat` and `even` code controls, for fourteen cases total. Every case runs all four arms with thinking on and off: 112 cells. Arm position rotates by case; mode order alternates by position. Each request starts a new conversation, uses temperature zero, a 2,048-token generation limit, and a 512-token thinking budget when thinking is enabled.

The client sends only a system message and user prompt to the loopback chat endpoint. It gives the model no tool or network access. The code controls are graded offline against the fixed input range; the other cases use the existing suite's exact or prose checks. This tests answers under fixed guidance, not autonomous tool use or a representative task distribution. A single run on this reused sample does not establish a general improvement.

## Run and replay

Use Python 3.11 or newer and a local llama.cpp `llama-server`. The `--code` controls require the offline grading image; build it from the repository root. The reference server uses one slot and these options; set `MODEL_GGUF` to the chosen model file and keep the model and version record with the run:

```sh
docker build -t skills-handoff:offline - < evaluations/ci/Dockerfile
llama-server -m "$MODEL_GGUF" -ngl 99 -t 5 -np 1 -c 32768 --host 127.0.0.1 --port 18475 --cache-ram 0
```

From the repository root:

```sh
python3.11 evaluations/personality/pilot.py --output .local/personality-pilot/raw.jsonl --model Qwen3.5-9B-Q4_K_M --code --dry-run
python3.11 evaluations/personality/pilot.py --output .local/personality-pilot/raw.jsonl --model Qwen3.5-9B-Q4_K_M --code
python3.11 evaluations/personality/pilot.py --output .local/personality-pilot/raw.jsonl --model Qwen3.5-9B-Q4_K_M --export evaluations/personality/results.jsonl
python3.11 evaluations/personality/report.py evaluations/personality/results.jsonl
```

The dry run prints identities and hashes without generating answers. The pilot appends and resumes only cells whose prompt hash, context hash, and model label match. Keep `.local/personality-pilot/raw.jsonl` private: it includes answers. The public export [results.jsonl](results.jsonl) removes answers but retains scores, hashes, usage, time, stop status, and mode evidence. [report.py](report.py) replays that sanitized log into Markdown and requires all 112 cells for the code run (or all 96 cells without `--code`); it rejects duplicates, errors, and mode mismatches. Report input and generated tokens separately, along with truncations and paired wins and losses. A truncated answer remains in the scored set.

## Decision rule

Set before observing results: shortlist `compact` for broader testing only if it matches or beats `current` in accepted cases in **both** thinking modes, loses no code case previously passed by `current` in the same mode, and reduces input tokens. Compare each mode and each code case in the report and public log. Regardless of this pilot's outcome, do not change installed profiles on this small reused sample.

## Findings from the local run

The [full results](results.md) cover all 112 cells. Every cell showed the requested thinking mode; one `compact` thinking response on `even` reached the 2,048-token limit. Accepted cases were:

| Variant | Thinking off | Thinking on |
| --- | ---: | ---: |
| `current` | 8/14 | 9/14 |
| `compact` | 7/14 | 8/14 |
| `no_quotes` | 7/14 | 9/14 |
| `no_role` | 8/14 | 11/14 |

All variants saw the same task-specific skill text; routing used the same candidate catalog. `compact` cut input tokens by about 19.5% against `current` in each mode, but it failed the prespecified promotion rule: it accepted fewer cases in both modes and lost a code control that `current` passed. `no_role`, the fixed skill guidance alone, had the highest thinking-on score at 11/14. This sample does not support promoting the compact role text.

Routing and exact editing passed in all 24 cells per mode (three cases in each group, four variants). The capacity questions passed in 7/12 thinking-on cells across variants and 0/12 thinking-off cells. Code attempts used fresh answers to the `sat` and `even` prompts, graded against the existing fixed vectors. `compact` failed `sat` with thinking on and `even` in both modes; its thinking-on `even` answer truncated. These failures matter even though writing and routing were stable.

The paired quote comparison is mixed: `compact` versus `no_quotes` had one win and two losses with thinking on, and no differences with thinking off. It does not isolate a reliable quote effect. This is one local 9B model run over fourteen reused cases without tools, so it covers neither broader tasks nor live profile selection. Thinking-on requests used a 512-token reasoning budget and a 2,048-token total generation limit; the earlier CI trials used thinking off with an 80-token answer limit for these non-code tasks and 1,536 tokens for code. Scores across those runs are therefore not directly matched.

The [autonomous maintenance follow-up](maintenance.md) tests the maintained builder role on three restored projects with the task skill held fixed.

The [builder transfer and lead review](transfer.md) compare the prior and revised role profiles on matched maintenance and evidence-review cases.
