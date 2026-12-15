# Does this repository layout help?

Use [organize-agent-ready-repository](../plugins/engineering-methods/skills/organize-agent-ready-repository/SKILL.md) to propose one change. For example, replace scattered links with a task table in the documentation index. Keep the same source, examples, skill inventory and verification commands. Save both trees and the exact diff. A new example or a new skill deserves a separate comparison.

## Prepare a small trial

Pick real tasks from different parts of the repository. Keep expected paths and checks outside the subject checkout. Verify each answer against **both** trees before starting.

| Prompt pattern | What the evaluator checks |
|---|---|
| Where is this input accepted and what verifies it? | Correct producer, consumer, current contract and a runnable check |
| Plan a change that affects two components. | Both owners, sequencing, compatibility and acceptance tests |
| Resolve a disagreement between a dated report and current behavior. | Current authority and evidence explaining the discrepancy |
| Fix this reproducible regression. | Independent failing test passes on the submitted patch and adjacent behavior still works |

Use the same neutral prompt in each condition. Avoid naming the desired skill or hinting at the new index. Check a routine task outside the changed area for extra work. Predeclare which omissions fail each task and what cost change would matter.

## Compare

Use A for today's tree and B for the proposed tree. From the collection root, generate a pilot schedule with your own stable task IDs.

```sh
python3 skills/run-reproducible-benchmark/scripts/agent_schedule.py --design pair --blocks 1 owner plan authority repair > schedule.csv
```

Run each row in a fresh session and copy. Follow the [evaluation guide](../plugins/engineering-methods/skills/run-reproducible-benchmark/references/agent-evaluations.md) for controls and records. For human trials, assign different newcomers to each version of a task or swap equivalent tasks between groups. Repeating the same question teaches the answer. Report human and agent outcomes separately.

Blind the grader to condition when possible. Show paired wins, ties and losses by task, time to first correct source, elapsed time, token costs and failures. Repeated sessions on four tasks still cover four tasks. Keep a change when it addresses a demonstrated problem within the declared budget. Record mixed evidence and test the disputed case on fresh tasks.

## Compare three routing locations

Use A for the existing layout, B for a short task map immediately after the root README title and C for the identical map immediately after the root `AGENTS.md` title. Preserve existing rules and check that each link works from both files. This measures the added map on top of existing guidance. Run a separate experiment if you want to replace existing routes.

```sh
python3 skills/run-reproducible-benchmark/scripts/agent_schedule.py --design three-condition --blocks 1 owner plan authority repair boundary regression > routing.csv
```

With six tasks this gives 18 sessions and uses each order once. Keep a separate result for repositories that lack one of the files. Inspect the actual instruction context and tool outputs for the map text. Record whether the agent followed the linked route separately. Include at least one question that requires rejecting a plausible but incorrect premise. Verify expected answers against the exact source fixture before scoring. Check citation paths and ranges against the version the agent saw.

## Test a short pointer

If agents skip a useful README map, compare the map alone with the same map plus a single pointer in root `AGENTS.md`. Alternate which version runs first across tasks. Keep both versions of the README identical. For example, a repository with a “Find your task” heading could use this line.

> For changes spanning components, consult “Find your task” in the root `README.md` before choosing the owning module.

Check three things separately. Did the host supply the pointer? Did the agent retrieve the map text? Did it choose the correct owner and verify its answer? Search for the actual map content in tool output. A matching heading or the pointer itself can give a false positive. Include routine tasks where opening another file may waste time. Keep the pointer only where the benefit justifies the added work.

## Why test locally?

[OpenAI's engineering report](https://openai.com/index/harness-engineering/) describes a short entry point into maintained documentation. [Anthropic's instruction audit skill](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-md-management/skills/claude-md-improver/SKILL.md) offers a review rubric for Claude projects. [OpenAI's docs-sync skill](https://github.com/openai/openai-agents-python/blob/main/.agents/skills/docs-sync/SKILL.md) checks documentation against implementation.

Results depend on the outcome measured. A [124-pull-request study](https://arxiv.org/abs/2601.20404) reported lower median runtime and fewer output tokens with repository guidance. A [study of issue resolution](https://arxiv.org/abs/2602.11988v3) found no general success improvement and over 20% higher average inference cost. Neither establishes a universally optimal directory layout.

## Which practices transfer?

| Source | Apply here | Check for a counterproductive change |
|---|---|---|
| [Anthropic CLAUDE.md Improver](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-md-management/skills/claude-md-improver/SKILL.md) | In `organize-agent-ready-repository`, audit executable commands, unusual conventions and conflicting instructions. | A high checklist score can reward redundant context. Require a task that benefits from each addition. |
| [OpenAI Agents SDK docs-sync](https://github.com/openai/openai-agents-python/blob/main/.agents/skills/docs-sync/SKILL.md) | In `maintain-technical-docs`, trace claims to code and changed behavior back to documentation. | Check the requested topic or revision. An SDK's language exclusions and build commands belong to that project. |
| [OpenAI skill evaluations](https://developers.openai.com/blog/eval-skills/) | In `run-reproducible-benchmark`, separate explicit invocation, natural discovery and nearby requests that should skip the skill. | A correct answer can come from a different route. Grade the answer independently of activation. |
| [OpenAI harness engineering](https://openai.com/index/harness-engineering/) | Keep a short entry point, reviewed plans for substantial work and executable checks for important invariants. | Try a fresh checkout. If a hidden file is required to finish the work, move that knowledge to a maintained location. |
| [Efficiency study](https://arxiv.org/abs/2601.20404) and [issue-resolution study](https://arxiv.org/abs/2602.11988v3) | Measure both cost and task success on matched inputs. | Faster completion or fewer output tokens alone cannot establish a correct patch. |

A scratch directory such as `.local/` is optional. Check the repository's existing convention and verify the intended file is ignored with `git check-ignore -v .local/plans/example.md`. A directory name alone confers no special Git behavior. Keep the only copy of a handoff, decision or required test input in a location available to the next contributor.
