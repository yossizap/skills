# Can a skill improve an implementation?

See the [matched skill comparison](EFFECT.md) for identical source evidence, separate navigation and research scores, and token costs as percentages.

Freeze six prompts before running. Two easy controls cover transfer counting and sign extension. Four harder cases exercise cascaded queues, atomic fanout, quantization and registered accumulation. Keep all cases regardless of outcome. Use all six arm orders once per block, reverse the order for a second GPT-5.6 block. Use one block for GPT-6.2 and local Qwen3.5-2B. Each answer gets one attempt with no test feedback.

The primary metric is complete agreement across all hidden inputs per case. Report the fraction of correct rows separately to distinguish a boundary miss from a broken implementation. Record format, runtime failures, input and output tokens and elapsed time. Treat this as a pilot. Keep the original traces out of the score.

## How to repeat the comparison

Use the [source preparation instructions](../README.md#prepare-the-inputs-once) for the UHD tree. Run these commands from `evaluations/navigation`. The published answers and scores replay without model access or code execution.

```sh
python3.11 grade_code.py
python3.11 grade_code.py --block main
python3.11 grade_code.py --block stretch
python3.11 diagnostic.py
python3.11 check_vectors.py "$work/source/uhd"
```

The second command needs Icarus Verilog. It checks every modeled hardware row against the pinned UHD sources. The transfer-counting control follows the handshake definition directly.

The archived text files freeze the builder and skill bodies used for this experiment. The old and new variants have identical quotation blocks. The role condition contains no skill. Each agent receives the same task and relevant Verilog files, with no shell access or expected results. This measures the effect of supplying a skill on implementation, independently of retrieval and routing.

| Case | Required behavior | Test inputs |
|---|---|---|
| beat | Collect only transferred bytes, preserving repeats | 16 rows, four transfers |
| extend | Sign extend a byte into a raw 13-bit word | All 256 bytes |
| tandem | Two registered UHD FIFOs in series | 768 cycles |
| fork | Atomic fanout to independently stalled FIFOs | 768 cycles |
| quantize | Predict the narrowed value and raw residual | All 512 inputs, seven widths, eight flag combinations |
| integrate | Model a registered accumulator and quantized tap | 768 cycles |

After the first results we added a separate challenge block. It uses one attempt per model and condition, without the balanced order of the main block. The CIC decimator tracks the output register, sampler and last comb stage for 2,048 cycles. The packet gate tracks the output beat and both pointers for 1,024 cycles with error rollback, stalls and flushes. Its parameters and stimulus differ from the older navigation case.

### Collect and execute new answers

Use a fresh directory and the same model setup as the [source extracts](../README.md#run-the-shorter-comparison). Wait for the local server to be ready before collection. Each request starts a new conversation. An interrupted collection skips completed cells on restart.

```sh
for model in gpt-5.6-sol gpt-6.2-sol qwen; do
  repeat=1
  if [ "$model" = gpt-5.6-sol ]; then repeat=2; fi
  python3.11 implement.py "$work/source/uhd" "$model" "$work/code" --repeat "$repeat"
  python3.11 implement.py "$work/source/uhd" "$model" "$work/code" --stretch
done
python3.11 grade_code.py --image "$IMAGE" --trials "$work/code" --save "$work/scored.json"
```

Set IMAGE to a locally available Docker image with Python 3.12. The pilot used Python 3.12.8. To execute the published answers again, pass only `--image "$IMAGE"`. The grader starts a disposable, unprivileged, network-disabled container per answer with no mounted source tree, read-only storage, CPU and memory limits. Review submissions before executing them. CI only reads the saved data.

The grader accepts plain code or a single Python fence. It passes the input sequence to solve once and compares JSON output outside the container. Integer results must match exactly, including shape. Incorrect lengths and execution errors get no rows. The hard-case percentage averages row fractions equally across the four main cases. One early state error may propagate for many cycles. For a mismatch, inspect `first` as a zero-based output position and reconstruct the input using [vectors.py](../vectors.py). Full-case success is the primary comparison.

Qwen used the same CPU model and disabled thinking as the previous comparison with a 640-token output limit. The two Codex models used low reasoning and the harness output limit. These are within-model comparisons. Timing includes model service and queueing. Calls overlapped, so timing differences alone cannot establish a speedup.

### Diagnostic replay on the older tasks

Use [run.py](../run.py) with `gate:old gate:new gate:step` and `bubbles:step bubbles:new bubbles:old`. The step condition adds an explicit request to the old skill to compute a recurrence in memory. These are exploratory reruns on known cases. Keep them out of the implementation score.

### DSP follow-up

The first decimator results exposed a simultaneous-update error. We froze another version of the DSP skill (snapshot) and compared it with the first revision (new) and the builder alone (role). Only GPT-5.6 ran this follow-up. The decimator is a diagnostic repeat. The previously unused interpolator is a related transfer test. It has its own shift table, reset logic and strobe dependencies. Each model answer must predict all 2,048 rows. These two related modules provide limited evidence for other DSP designs.

```sh
python3.11 grade_code.py --followup
python3.11 implement.py "$work/source/uhd" gpt-5.6-sol "$work/followup" --repeat 2 --followup
python3.11 grade_code.py --trials "$work/followup" --image "$IMAGE"
```

Keep the follow-up directory separate. Its decimator cells share names with the first block. Use [the results](RESULTS.md) to distinguish prompt revisions and see the first failures.

### Add one local model

The [implementation pairs](LOCAL.md) use the builder and builder plus the relevant skill. The runner alternates which condition goes first across the eight cases. There are 16 requests per model. It uses the archived snapshot for bit-exact verification and the new text for AXI and Verilator. These matched the installed skill bodies during collection.

Replay existing scores with `python3.11 grade_code.py --local`. For another model, give each model and quantization a unique alias. Set MODEL to the completed GGUF and ALIAS to its short name. Check its SHA-256 against its publisher or acquisition manifest. Start the server using the same settings in a separate terminal.

```sh
llama-server -m "$MODEL" -a "$ALIAS" -ngl 99 -t 5 -np 1 -c 8192 --reasoning off --host 127.0.0.1 --port 18473 --cache-ram 0
```

From the navigation directory, use the same staged UHD tree and local grading image as above. The runner checks the served alias and skips existing responses. Use a separate output directory for a repeat. Keep the scored file outside the trial directory.

```sh
python3.11 local_pair.py "$work/source/uhd" "$ALIAS" "$work/$ALIAS"
python3.11 grade_code.py --trials "$work/$ALIAS" --image "$IMAGE" --save "$work/$ALIAS.json"
```

To check selection, investigation and review, stage the full navigation sources at the same revision used for the experiment. Keep these responses separate from code submissions. The 52 requests use the archived FPGA menu and the checkout’s role and skill text. Record the checkout revision when repeating the experiment.

```sh
python3.11 local_stages.py --collect "$work/source" "$ALIAS" "$work/stages/$ALIAS"
python3.11 local_stages.py --scores "$work/stages/$ALIAS"
python3.11 local_stages.py  # replay the published responses
```

### Vary the answer allowance

Keep the same server, prompt files and staged sources. The server's `-c 8192` covers the prompt and answer together. The client defaults to 1,536 answer tokens. Use a fresh directory per allowance and model. To reproduce the longer run from the navigation directory, use the following commands.

```sh
python3.11 local_pair.py "$work/source/uhd" "$ALIAS" "$work/long/$ALIAS" --max-tokens 3072
python3.11 grade_code.py --trials "$work/long/$ALIAS" --image "$IMAGE" --save "$work/long-$ALIAS.json"
python3.11 grade_code.py --extended  # replay the published longer run
```

Confirm that each prompt token count matches its original and that the longest prompt plus the requested allowance fits the slot. If a larger slot is necessary, set `-c` when starting the server and repeat both conditions at that size. Match the model, quantization, decoding settings and skill snapshot. Separate the two controls (beat and extend) from the six hard tasks. A response can hit the limit and still parse, so inspect finish reasons independently of grades.

### Read UHD sources and repair a submission

The [32K pilot](REPAIR.md) keeps the full skill and allows one correction after a failed public check. Run from the navigation directory. Use the staged UHD checkout, verified model and grading image described above. Start one server at a time.

```sh
llama-server -m "$MODEL" -a "$ALIAS" --no-mmap -ngl 99 -t 5 -np 1 -c 32768 --reasoning off --host 127.0.0.1 --port 18473 --cache-ram 0
```

In a second terminal, set the same alias. Use a fresh directory per experiment. Repeat the collection command for each model with its own server. Completed files for that alias are skipped when resuming.

```sh
python3.11 check_vectors.py "$work/source/uhd"
python3.11 repair.py "$work/source/uhd" "$ALIAS" "$work/repair" --image "$IMAGE"
python3.11 repair_report.py --trials "$work/repair" --save "$work/repair.json"
python3.11 repair_report.py                         # offline archive replay
python3.11 repair_report.py --image "$IMAGE"        # execute archived submissions again
```

The final command uses Docker and compares both public and held-out grades with the archive. Plain replay validates pair coverage, response limits, repair eligibility and grade counts without executing submissions.

For the exploratory Qwen 9B follow-up, start the same server using alias `qwen9`. Run `python3.11 chat_repair.py "$work/source/uhd" "$work/chat" --image "$IMAGE"`. It reuses the archived first submissions and public diagnostics. The original task, the assistant's submission and the feedback occupy separate chat turns. Use `--archive` to supply a fresh collection from the main pilot. The default report includes the six [archived chat retries](chat-repair.json).
