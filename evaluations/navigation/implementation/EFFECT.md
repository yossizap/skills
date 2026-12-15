# How much does adding a full skill change the result?

**The AXI-Stream skill helped implement packet lengths on both Qwen configurations.** Both passed immediately with the skill and failed even after repair without it. The result covers one feature repeated on two models. Signed encoding added no complete passes. Keep the full skill for that kind of handshake work. This pilot offers little evidence for automatically loading it on every stream question.

| Activity | Role only | Role + skill | Change in success | Change in total tokens |
|---|---:|---:|---:|---:|
| Small feature additions | 1/6 | 3/6 | +33.3 pp | +13.4% |
| Easy controls | 1/6 | 2/6 | +16.7 pp | +188.7% |
| Hard UHD code | 0/6 | 0/6 | 0 pp | +38.1% |
| First-file choice | 0/27 | 0/27 | 0 pp | +80.5% |
| Source research | 13/36 | 12/36 | −2.8 pp | +44.8% |
| Evidence review | 10/36 | 10/36 | 0 pp | +57.2% |
| Assembly interpretation | 10/36 | 8/36 | −5.6 pp | +46.8% |

Coding rows use the final held-out score. Across all 18 coding pairs, first attempts passed 2 without skills and 3 with them. After feedback the counts were 2 and 5. Total tokens rose from 108,281 to approximately 163,382 (+50.9%). Input and output include 67 submissions across both arms. No hard case passed. The easy gain came after repair on Qwen 4B. On Qwen 9B the assisted transfer counter needed a retry where the role alone passed immediately. The Qwen 9B sign extension fell from 134 to 1 correct outputs out of 253 despite both submissions receiving the same failing grade.

### Limits on interpretation

- The file menu produced strong position preferences. Granite returned digit 1 on all 36 requests and Qwen 4B used only 0 and 1. None of the 27 pairs picked the correct item consistently in both orders. This instrument cannot establish whether a skill improves autonomous search. A better follow-up would let the assistant search files and require a source location and evidence.
- For assembly, three claims improved and five regressed. Source research lost one claim. These differences are too small and the responses too sensitive to format to infer harm. The answer keys for the original arithmetic examples were checked by assembling and executing the functions locally. No external reversing service was exercised.
- The maximum retained prompt plus answer was about 26,745 tokens. No request exhausted the 65,536-token slot. A 19,416-token fanout repair ended naturally but failed to parse. As a diagnostic, extracting the last Python block alone matched just 26/768 rows. The official score keeps the original failure.
- Twelve attempts stopped for repetition, three without and nine with skills. During collection we introduced streaming on an unfinished transfer-counter trial, then added digit normalization on an unfinished sign-extension trial. We restarted those unfinished requests. Early abandoned work is excluded from token totals. After the first assisted Qwen 9B decimator answer stalled, we kept its partial text as a failure and added a stop for 384 consecutive nonblank comment lines with fewer than 256 distinct lines. These changes make the cost comparison exploratory. The [archive](effect.json) preserves the submissions, including failures. Fresh collection uses the final checks throughout.
- A separate Qwen 4B prompt experiment clarified that the caller supplies the list later. Results improved from two to four passes out of four. The gain came from stalled-byte filtering in both conditions. Low-byte conversion already passed both ways. This tests wording, without changing weights or skills.

## Matched experiment

Within each [model build](models.json), compare the same role alone and with the relevant skill. One request per condition and task, alternating which condition runs first. Temperature zero, seed 123, thinking disabled. Pool matched outcomes by activity. A gain is a failure turned into a success. A loss is the reverse. Report the difference in percentage points alongside counts. Each coding task appears on three models, so a single result moves a six-pair category by 16.7 points. The same task repeated on multiple models supplies limited independent evidence.

**Coding.** The [runner](../effect.py) supplies the same relevant files to both conditions. Both see the entire requested function contract. Beat counting and byte sign extension are controls. The hard simulations cover atomic FIFO fanout and CIC decimation. Two feature tasks add signed little-endian encoding and completed packet lengths to simple existing behaviors. These are small functions. The exercise measures behavior on hidden inputs and does not assess maintainability or integration into a production build.

A public test failure permits one replacement. The next user turn names the failure, shows the first input item and includes the public trace and expected outputs. Grade the initial and final submissions on separate hidden inputs. A pass requires exact agreement on all outputs. Cost includes the prompt and answer for each request, including the entire retry. Use percentage change relative to the same requests without skills. Repeated input counts toward context use even when a server caches it. This measure does not estimate billing or GPU time.

**Other activities.** The [probes](../effect_probes.py) reverse each menu or claim order. A unit counts only when correct both ways. One first-file choice per navigation question, including a no-lookup control. Source research uses UHD and a carrier configuration. Review uses ImageMagick and an audio timing report. Reverse engineering uses two original x86-64 arithmetic functions. Six factual predictions per excerpt or function. The constrained responses measure first-file selection and evidence interpretation. They leave multi-hop search, tool invocation and report quality untested. No access to repositories beyond the staged files is needed.

**Context.** The server has one 65,536-token slot and context shifting disabled. Code generation requests use the server's remaining space, with no smaller answer cap. The separate factual probes use a fixed digit grammar. Repetition detection checks every 128 streaming chunks. It stops an exact suffix repeated at least eight times over at least 1,024 characters, also checking digit-normalized text after 4,096 characters. A cycle counts as an attempt. These checks can also stop repetitive valid code. The server does not return final usage for an interrupted stream, so the runner can retokenize the retained prompt and partial answer with the same server. These counts approximate interrupted calls. The report omits any cost pair with missing usage and keeps its quality scores.

## Reproduce

From the navigation directory, use the [staged source and local image](README.md) and a fresh work directory. Start each model separately with its manifest alias.

```sh
llama-server -m "$MODEL" -a "$ALIAS" --no-mmap -ngl 99 -t 5 -np 1 -c 65536 --no-context-shift --reasoning off --host 127.0.0.1 --port 18473 --cache-ram 0
```

In another terminal, run the same commands for each alias. Keep the checkout fixed. The controls and hard tasks use the archived skill texts. The feature tasks use the same archived builder with the checkout's skill bodies. The probes use the checkout's profiles and skills.

```sh
python3.11 effect.py "$work/source" "$ALIAS" "$work/matched/code" --image "$IMAGE"
python3.11 effect_usage.py "$work/source" "$ALIAS" "$work/matched/code"
python3.11 effect_probes.py "$work/source" "$ALIAS" "$work/matched/probes"
python3.11 effect_report.py --dir "$work/matched"
python3.11 effect_report.py                 # replay the archived results
python3.11 effect_report.py --image "$IMAGE"  # re-execute in Docker
```

The separate [wording check](../effect_clarity.py) uses Qwen 4B and two fresh tasks, with neither retries nor public examples. Run `python3.11 effect_clarity.py "$work/matched/clarity" --image "$IMAGE"` against that server.
