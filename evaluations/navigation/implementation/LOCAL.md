# Where does assistant guidance help?

See the [32K repository and repair pilot](REPAIR.md) for source selection, executable feedback and held-out results.

The clearest gain was in choosing between related FPGA skills. Both Qwen assistants improved on defining transactions and verifying an existing host/RTL integration. Keep those descriptions distinct. This small sample gives little reason to load full skills unconditionally.

Each cell shows correct units before → after adding guidance. All three used Q4_K_M. The [manifest](models.json) identifies the exact builds.

| Step | Granite 3.1 1B | Qwen3.5 4B | Qwen3.5 9B |
|---|---|---|---|
| Select a skill or skip it (9) | 0 → 0 | 3 → 5 | 6 → 8 |
| Investigate source (12 claims) | 4 → 4 | 3 → 2 | 6 → 6 |
| Review evidence (12 claims) | 2 → 2 | 2 → 2 | 6 → 6 |
| Implement a function (8 tasks) | 0 → 0 | 0 → 1 | 1 → 1 |

Qwen 4B also gained bit-exact verification but chose cocotb for a trivial byte count in one menu order. It lost a claim about whether the carrier host lists usb3-1. Its sole new implementation pass was the simple transfer counter. No hard implementation gained a pass.

Partial results moved both ways. Granite’s sign extension improved from 1 to 128 correct outputs out of 256. Qwen 4B fell from 18 to zero out of 768 on tandem. Qwen 9B finished the integrator with 2 of 768 outputs correct without the skill. Its assisted response hit the limit and failed to parse.

Across eight implementation requests, guidance added 5,426 input tokens for Granite and 5,002 for each Qwen assistant. Answer-limit hits changed from 3 to 3, 2 to 1 and 5 to 6 respectively. On the Qwen 9B transfer counter, both answers passed but output grew from 27 to 265 tokens. The fixed budget limits conclusions about harder tasks. Keep the easy controls and the full skills for the next comparison.

## Why the hard cases failed

The largest prompt used 4,795 of 8,192 tokens. Every request had room for its full 1,536-token answer allowance. Adding a skill did not reduce that allowance.

The six hard cases exclude beat and extend. Count a limit hit from the recorded finish reason even if the grader reports a syntax error. For the comment counts, count nonblank answer lines whose first nonspace character is `#`. These are line counts, not token estimates.

| Assistant | Limit hits, role → skill | Comment lines, role | Comment lines, skill |
|---|---|---|---|
| Granite 1B | 3 → 3 | 195/318 | 103/403 |
| Qwen 4B | 2 → 1 | 25/325 | 0/259 |
| Qwen 9B | 5 → 6 | 386/636 | 395/524 |

The [prompt](../implement.py) already requests code only. Both Qwen 9B fork answers discuss state preservation in comments until they cut off. Qwen 4B produced no full-line comments with guidance and still failed all six hard tasks. Two of those answers raised ValueError. A universal instruction to write fewer comments would miss that failure mode.

## Doubling the answer allowance

The [second run](extended.json) repeats all 48 requests at 3,072 answer tokens. Replay it with `python3.11 grade_code.py --extended` from the navigation directory. The GGUF metadata reports context lengths of 131,072 for Granite and 262,144 for both Qwens. Those are declared capacities. We tested one 8,192-token slot. The longest prompt plus the new allowance required 7,867 tokens. The runner kept the original prompts, skill versions and decoding settings. All prompt token counts matched. A separate routing probe shared the server during early controls, so avoid timing comparisons.

Each row covers six hard tasks. Arrows show the change from 1,536 to 3,072 answer tokens. A scorable answer returned a list of the required length and could still be entirely wrong. Count limit hits separately, since even truncated code can sometimes return a list.

| Assistant | Guidance | Limit hits | Scorable answers | Full passes |
|---|---|---|---|---|
| Granite 1B | Builder | 3 → 3 | 1 → 1 | 0 → 0 |
| Granite 1B | Builder + skill | 3 → 2 | 0 → 0 | 0 → 0 |
| Qwen 4B | Builder | 2 → 1 | 1 → 1 | 0 → 0 |
| Qwen 4B | Builder + skill | 1 → 0 | 1 → 1 | 0 → 0 |
| Qwen 9B | Builder | 5 → 3 | 1 → 2 | 0 → 0 |
| Qwen 9B | Builder + skill | 6 → 5 | 0 → 1 | 0 → 0 |

All 12 easy answers were identical to the first run. The only newly scorable pair was Qwen 9B on the UHD decimator. The builder matched 2 of 2,048 outputs and missed the first row. The assisted version matched 13 and first diverged at index 3. In the assisted loop, the program sets `new_differentiator[i]` to `new_pipeline[i-1]` and then subtracts those equal values. In the staged UHD source, `fpga/usrp3/lib/dsp/cic_decim.v` lines 65–66 read the previous pipeline and differentiator registers on the same edge. Extra generation room exposed the error without fixing it.

These single-function probes prohibit tools and tests. A next experiment could supply one failing example and allow a repair attempt, keeping the first attempt and scoring the revision on separate inputs.
