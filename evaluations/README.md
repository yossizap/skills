# Evaluations

Original evaluation code is [Apache-2.0](LICENSE-CODE). Original fixtures and documentation use [CC BY-SA 4.0](../LICENSE). Referenced projects retain their own terms.

Choose a question before comparing scores. A correct first skill choice does not establish that the resulting implementation works.

[GitHub Actions](ci/README.md) runs offline checks on pushes and runs live CPU benchmarks on guidance changes and releases.

The [CPU engineering reference](ci/performance.md) records the complete four-arm 4B/9B workload and its measured limits. The [personality review](ci/personality-review.md) analyzes paired role-guidance outcomes.

| Question | Evidence | What can be reproduced |
|---|---|---|
| [Which skill would the model choose?](routing/README.md) | 207 distinct requests. Revised guidance scored 46/47 on the fresh challenge versus 43/47 without it. | Prompts, archived guidance, live runner, predictions, paired scoring and usage |
| [Can another agent use a new repository?](handoff/README.md) | Python and C++ creator and consumer pairs | Live runner, independent checks and usage replay |
| [PCB decisions](pcb/README.md) | Placement, service access, terminal changes and conflicting evidence | Paired responses and offline verifier fixtures |
| [Do full skills improve autonomous tool use?](navigation/AUTONOMOUS.md) | Six paired tasks per assistant and a separate coding follow-up. Both Codex configurations reached the ceiling. | Saved grades, tool evidence, token counts, model runners and optional execution of submitted code |
| [Can an agent implement a UHD model?](navigation/implementation/README.md) | Handshake and signed arithmetic controls, FIFO and DSP models, packet rollback and CIC decimation | Source staging, three prompt conditions, isolated code grading and RTL cross-checks |
| [Can agents trace a real system and recover with hints?](navigation/README.md) | Five source tasks and three open investigations with fixed follow-ups | Public source staging, simulation checks, model answers and human review sheets |
| [Do role and skill quotations help?](cues/README.md) | Four variants on 32 decisions, with separate format and structured-answer checks. | Cases, scoring keys, runners, responses, timing and token counts |
| [Does Vale help technical editing?](prose/README.md) | 60 passages. Both conditions scored 19/20 on the independent set. | Corpus, rule checks, live runner, model answers and blinded judgments |
| [How did selected skills perform on public tasks?](earlier/README.md) | Six adapted Superpowers Evals and SkillsBench cases. Three full passes each for baseline, selected collection methods and selected Superpowers methods. | Per-case grades, time and token aggregates. Original task execution is outside this package. |
| [Do catalog, local skills and navigation interact?](methods/README.md) | Earlier paired, four-way, skill-source and layout trials. The added catalog passed 15/30 completed pairs versus 16/30 at baseline. | Counts and arithmetic only. The underlying projects, prompts and execution records are private. |

## Reading the results

**Replay** recalculates summaries from saved observations. **Rerun** collects new observations with a model and may require staged public sources, toolchains or containers. **Historical evidence** supports only the checks described in its row. Private task inputs are excluded.

## Replay without a model

From the checkout root with Python 3.8 or later, run:

```sh
sh evaluations/replay.sh
```

These commands use the standard library and saved observations. They neither contact a provider nor require Vale. Live trials use a local model or incur Codex model usage. Record the actual model, skill visibility, host version, conditions and cache state. Treat published prompts as regression tests after tuning. For a new comparison, hold back fresh requests and report failed sessions.

[Design a matched trial](../plugins/engineering-methods/skills/run-reproducible-benchmark/references/agent-evaluations.md) · [Test a repository layout](../docs/repository-layout-trial.md)
