# Can an assistant fix a failed UHD implementation?

See the [matched comparison](EFFECT.md) for the follow-up with identical source files and separate navigation checks.

**No repair produced a new held-out pass.** The builder alone and the builder with a full skill each solved the Qwen 9B transfer counter. The other controls and both hard tasks failed in both conditions. This is a small diagnostic run with one trial per task, model and condition. It gives little evidence for changing the skill text.

| Across three models and four tasks | Builder | Builder + skill |
|---|---:|---:|
| Controls passed, first → final | 1 → 1 of 6 | 1 → 1 of 6 |
| Hard tasks passed, first → final | 0 → 0 of 6 | 0 → 0 of 6 |
| Repairs identical to first answer | 7 of 11 | 6 of 11 |
| Repairs passing public tests | 0 of 11 | 1 of 11 |
| Answers hitting the limit | 1 of 23 | 2 of 23 |
| Input tokens across all requests | 205,969 | 211,504 |
| Output tokens across all requests | 11,828 | 13,325 |

### Where the process broke down

- **Retrieval.** Five of six fanout trials selected FIFO. Only one of six decimator trials selected DSP. The menu order was fixed and Granite selected FIFO every time. In the Qwen 9B transfer control, the skill condition opened FIFO and used 10,914 prompt tokens for the submission. The builder alone skipped retrieval and used 637. Both passed.
- **Implementation.** The Qwen 9B builder that selected DSP unpacked the entire input trace into six variables. Python raised a ValueError. The assisted run skipped DSP and matched 53 of 2,048 held-out rows. The two conditions received different evidence, making the independent contribution of the skill uncertain.
- **Repair.** Qwen 4B with the skill returned the constant list `[3, 8065, 8190]` for sign extension. This passed the visible examples and failed the hidden length check. Keep hidden inputs separate and vary the number of examples.
- **Chat format.** Five of six Qwen 9B retries were identical to their first answers. In an exploratory [follow-up](chat-repair.json), the same six failures received the feedback as a separate user turn after the assistant submission. Three repeated the original answer. Neither format rescued a held-out case. The follow-up shared GPU time with other runs, so timings are unsuitable for comparing formats.

For the next comparison, give both arms the same small set of relevant files and score file selection separately with a reversed menu. Retain the full skill. Check the first failing input shape before sending a long trace.

## What the assistant can do

The [runner](../repair.py) uses a staged public UHD checkout, a single 32,768-token slot and up to 4,096 output tokens per submission. Each [model](models.json) receives the builder role alone and the same role with one full skill. The first condition alternates by task. The FPGA tasks use the archived AXI-Stream guidance and the arithmetic tasks use the bit-exact snapshot. Each trial starts fresh with seed 123, temperature zero and thinking disabled.

1. Choose a read from the menu of actual filenames. The runner provides eight FIFO files, ten DSP files or no files. One digit selects the bundle. This measures a bounded source choice. There is no unrestricted shell, file search or network access.
2. Implement a Python model of the requested behavior. The task follows the selected source again to keep the requested output in view.
3. Compile and run the answer in a disposable offline Python container. On failure, send the previous answer, public diagnostic, inputs and expected outputs in one user message with the original task. Allow one complete replacement. Passing the public test ends the trial.
4. Grade every submission independently on held-out inputs after the last model call. The final score always uses the last submission, including a regression. Cases require exact agreement on every output. An invalid output length scores zero. A correct row count alone earns no credit.

| Task | Public check | Held-out check |
|---|---|---|
| Transfer counting | Four cycles including a repeated byte | 16 cycles with different bytes |
| Sign extension | Three bytes across the sign boundary | The remaining 253 bytes |
| Atomic fanout | First 48 cycles of seed 723 | 768 cycles of seed 2671 |
| CIC decimation | First 48 cycles of seed 724 | 2,048 cycles of seed 331 |

The hard cases use different input streams with the same scheduling rules. They test generalization to new samples within those rules. The Icarus check compares the public and original hardware vectors against the staged RTL. Transfer counting uses the handshake definition directly.

[Reproduce or replay](README.md#read-uhd-sources-and-repair-a-submission) the [saved trials](repair.json). Reported tokens include selection and every submitted answer. The pilot changes retrieval, formatting instructions, submission budget and feedback together relative to the older single-response runs. Compare the two arms within the pilot. A different source choice can change the evidence available to the builder.
