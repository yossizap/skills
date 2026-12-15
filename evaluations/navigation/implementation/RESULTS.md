# What changed when the agent received a skill?

The strongest evidence concerns **which operations produced the wrong values**. We can reproduce three failures and fix each with one change to a generated program. The results do not show a consistent effect of changing the prompt. Keep the clocking guidance for its technical value.

## Main block

Each model saw the same source and task in three conditions. Role means the builder alone. Old adds the previous relevant skill. New adds the first revision. The revision emphasized independent handshake boundaries, the distinction between edge transfers and settled state, and conversion at the hardware width. All quotation blocks stayed fixed.

| Model | Condition | Easy | Hard | Total seconds | Input tokens | Output tokens |
|---|---|---:|---:|---:|---:|---:|
| GPT-5.6 Sol low | Role | 4/4 | 7/8 | 203 | 135,391 | 5,696 |
| GPT-5.6 Sol low | Old | 4/4 | 8/8 | 212 | 142,015 | 5,684 |
| GPT-5.6 Sol low | New | 4/4 | 8/8 | 214 | 142,654 | 6,167 |
| GPT-6.2 Sol low | Role | 2/2 | 4/4 | 75 | 81,049 | 1,084 |
| GPT-6.2 Sol low | Old | 2/2 | 4/4 | 67 | 84,362 | 948 |
| GPT-6.2 Sol low | New | 2/2 | 4/4 | 69 | 84,698 | 1,030 |
| Qwen3.5-2B | Role | 0/2 | 0/4 | 381 | 6,248 | 2,133 |
| Qwen3.5-2B | Old | 1/2 | 0/4 | 385 | 9,586 | 3,010 |
| Qwen3.5-2B | New | 0/2 | 0/4 | 563 | 9,924 | 2,943 |

GPT-5.6 ran two blocks with the second order reversed. One role-only quantizer tested whether all retained bits were one while also requiring the sign bit to be zero. Those conditions cannot coincide. Excluding the sign bit fixed all 504 mismatches. Both skill versions passed both attempts. One changed outcome gives little basis for ranking them.

## Additional challenges

| Model | Role | Old | New |
|---|---|---|---|
| GPT-5.6 Sol low | Both passed | Packet passed | Packet passed |
| GPT-6.2 Sol low | Both passed | Decimator passed | Both passed |
| Qwen3.5-2B | Neither passed | Neither passed | Neither passed |

### Small-model limits

Across the main and additional blocks, 17 of 24 Qwen answers hit the 640-token ceiling and failed parsing. Of the seven remaining programs only one passed. The original AXI skill preserved an easy win on the transfer counter. The revised answer filtered on valid alone and returned entire rows instead of bytes. The role-only answer compared the whole row with 1. This single observation warrants another small-model test before treating the revision as interchangeable. These results apply to this output budget and runtime. They cannot estimate performance with a larger generation budget.

The GPT-5.6 skill-assisted decimators both failed at index 3. With simultaneous input and output strobes the software sampled an integrator after updating it. The RTL's separate clocked blocks sample the same pre-edge state. Reading the previous value when integration occurred fixed both programs from 45/2,048 to 2,048/2,048. The unassisted builder got this right on the first try. GPT-6.2's old-skill packet model raised a NameError.

To rerun these three GPT-5.6 counterfactuals from the navigation directory, use `python3.11 isolate.py --image "$IMAGE"`. It runs the saved answer and a copy with one expression changed. The recorded grades always use the original answer.

### Follow-up on simultaneous updates

The final [bit-exact skill](../../../plugins/fpga-verification/skills/bit-exact-verification/SKILL.md) adds a shared snapshot across clocked blocks. The follow-up compared that change against the first revision and the builder alone. All three conditions passed both repetitions of the decimator and both of a related, previously unused interpolator. So the technical error is understood, while the improvement from adding the instruction remains unproven.

## Why the original score fell

In the [earlier navigation pilot](../RESULTS.md), a single missed acceptance shifted several packet timing groups. The answer got the delivered payload sequence right. The FIFO answer missed one post-edge invalid cycle. The original role-only packet answer also missed one stall. The task-only packet run issued Python arithmetic commands, while the two guided runs did not. The logs cannot establish what caused the different tool choices.

On a repeat of those same two tasks, the old prompt passed the packet trace. Its FIFO answer contained an extra bracket. After removing it, four of five groups matched and the fifth omitted cycle 145. The first pilot omitted cycle 137 instead. The revised prompt and the explicit calculation condition each passed both tasks. One successful replay on a known case is weak evidence for a prompt effect. Run `python3.11 diagnostic.py` for the strict and manually recovered counts.

## Preserve earlier controls

The [skill-source comparison](../../methods/README.md) recorded 6/12 passes with shared skills alone versus 4/12 without either source. A separate example diagnostic moved from 0/8 to 4/8. A different public planning sample favored the baseline 4/4 versus 1/4. The [earlier public fixtures](../../earlier/README.md) preserved two small Superpowers passes across the default, selected collection and Superpowers methods. The [routing study](../../routing/README.md) found 46/47 versus 43/47 on its fresh challenge. These studies measured different outcomes. None is pooled into this implementation score.
