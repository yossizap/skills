# Source navigation pilot

## Full source tasks

Both Codex models ran at low effort. Each row covers one run on each of five cases. The primary comparison keeps the role fixed. Giving the agent a skill body changes its instructions and its context length. Neither the role nor its paired skill was selected by the model. The task-only rows provide a separate baseline.

| Model | Prompt | Correct groups /26 | All groups /5 | Strict /5 | Anchors /31 | Median seconds | Input incl. cached | Cached | Output |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GPT-5.6 Sol | Role | 25 | 4 | 3 | 27 | 74.10 | 1,185,187 | 976,179 | 16,267 |
| GPT-5.6 Sol | Role + skill | 21 | 3 | 2 | 26 | 59.44 | 1,086,198 | 900,136 | 15,890 |
| GPT-6.2 Sol | Role | 26 | 5 | 5 | 28 | 46.43 | 666,621 | 563,023 | 7,311 |
| GPT-6.2 Sol | Role + skill | 26 | 5 | 5 | 27 | 45.95 | 666,638 | 572,151 | 7,901 |
| GPT-5.6 Sol | Task only | 26 | 5 | 4 | 27 | 98.52 | 1,799,535 | 1,582,547 | 16,754 |
| GPT-6.2 Sol | Task only | 26 | 5 | 4 | 27 | 43.25 | 723,439 | 628,339 | 7,989 |

The difference on GPT-5.6 came from two UHD simulations. With the role alone it added a stall on cycle 6. With the skill supplied it missed acceptance on cycle 16, then mispredicted output timing, packet boundaries and stalls despite getting every transferred word right. In the other simulation it omitted cycle 137 from the BRAM FIFO’s invalid cycles. Those five missed groups represent two related timing problems. Counting them as five independent failures would exaggerate the evidence.

Strict scoring checks the exact typed array. After inspecting outputs we also accepted separate data and control arrays in ingress and string representations of depth and comment presence in thumbnail. Both choices are recorded in [score.py](score.py). The anchor count checks whether one of up to three cited lines per expected file matches a source pattern. It cannot establish that the explanation is correct. Recheck against the staged trees with `score.py --source`.

The role-only runs followed the first two conditions. Trial order, caching, background load and model variability can all affect these figures. Aggregate input counts include repeated context on each tool call. The lower median on five runs is insufficient evidence of a speedup. GPT-6.2 reached the accuracy ceiling. Keep the simulator checks and test new traces before changing a skill.

## What a second attempt revealed

In the audio case GPT-5.6 with the role and skill recommended the fastest variant even though its parity measurement belonged to the reference implementation. After the first hint it recognized the difference in provenance and still recommended the variant. After the second it withdrew that recommendation. The role-only response made the same initial recommendation and withdrew it after the first hint. The task-only first attempt caught the mismatch but accepted a truncated timing array. Its first revision required four timestamps.

Initial carrier answers found the boot override. The first hint elicited the dynamic layer connection. Check any proposal to delete a whole override against its other effects. A plausible patch plan is insufficient evidence of a successful boot.

The C64x source includes its own execution guides. Tool logs show agents consulted them. This case measures the added value of the supplied prompt in a documented repository. It cannot isolate the upstream guides' effect.

These are observations from reviewing saved responses. The reference checks are available to independent reviewers. All 27 staged answers are saved for blind review. No automatic judge assigned a quality score. We have no evidence from this study that a particular model produced the original optimizations.


## Identical excerpts

Six source excerpts each have three true and three false claims. We reversed claim order and mapped decisions back to the original order. A response must contain exactly six binary digits after trimming surrounding whitespace. Invalid replies earn no points. Always answering false scores 36/72 and 18/36 in both orders.

The question and evidence were identical across models. The surrounding runtimes differ. Codex supplies additional system instructions. Qwen3.5-2B Q4_K_M used a local llama.cpp CPU server with thinking off, a 48-token answer limit and temperature zero. It could neither search the tree nor run the simulations in this comparison. Neither could the two hosted models. The separate format-constrained Qwen run limits decoding to six digits. Timing includes queueing on one shared CPU slot. The raw JSONL files include input and output tokens per request.

| Model | Prompt | Valid /12 | Correct /72 | Correct in both orders /36 |
|---|---|---:|---:|---:|
| GPT-5.6 Sol | Role | 12 | 66 | 31 |
| GPT-5.6 Sol | Role + skill | 12 | 66 | 31 |
| GPT-6.2 Sol | Role | 12 | 71 | 35 |
| GPT-6.2 Sol | Role + skill | 12 | 72 | 36 |
| Qwen3.5-2B | Role | 2 | 6 | 3 |
| Qwen3.5-2B | Role + skill | 2 | 6 | 3 |
| Qwen3.5-2B constrained | Role | 12 | 37 | 10 |
| Qwen3.5-2B constrained | Role + skill | 12 | 32 | 10 |

Every valid unconstrained Qwen reply was six zeroes. With output constrained, Qwen still got only 10 claims right in both orders per arm. The additional skill increased reported input from 13,646 to 20,278 tokens across 12 requests. The model server reported unused block 24 tensors when loading this file. These observations apply to this runtime and quantization. We would not rely on it to grade an open investigation.

GPT-5.6 tied in aggregate but missed different claims. GPT-6.2 gained one ImageMagick decision and hit the ceiling. Preserve the shorter cases as controls. Before revising the instructions, repeat on unseen tasks where both the diagnosis and a working change can be independently checked.
