# Do Chinese engineering cues help?

This exploratory comparison tests decisions made with a role and skill already supplied. It does not test automatic routing, model training history or repository changes. We used eight workflows, six roles and 32 new cases. Each question has four choices. The tasks cover benchmarking, fixed-point arithmetic, charts, change review, debugging, technical authority, memory growth and editing.

## Conditions

| Arm | Prompt |
|---|---|
| A | Earlier roles and skills from [the archived prompts](baseline.json), including their quotations |
| B | Revised English guidance with the Chinese and pinyin quotation blocks removed |
| C | Revised guidance including the role and skill quotations |
| D | C plus one extra English analogy from [the task file](tasks.tsv) |

Compare A with C for the whole revision, B with C for the quotations and C with D for the additional analogy. B retains the same English applications as C, including any imagery already in the role. Alphabetical labels in these tables are unrelated to the shuffled answer choices.

Each group rotates through ABDC, BCAD, CDBA or DACB, balancing position and adjacent pairs across four groups. The answer key is in [original option order](key.txt). The runner shuffles options once per case with a fixed seed and applies the same permutation across arms. Neither runner sends the key. One observation per cell makes these descriptive results. Four responses from one prompt are clustered.

## Results

| Measurement | A earlier | B English | C revised | D extra analogy |
|---|---:|---:|---:|---:|
| GPT-5.6 Sol low, strict batch score /32 | 32 | 31 | 28 | 32 |
| GPT, ignoring whitespace /32 | 32 | 31 | 32 | 32 |
| GPT, structured arrays exact /4 | 3 | 3 | 3 | 3 |
| GPT, structured fields allowing separators /21 | 21 | 21 | 21 | 21 |
| Qwen3.5-2B, valid batch replies /8 | 0 | 0 | 0 | 0 |
| Qwen, individual decisions /32 | 9 | 17 | 15 | 11 |
| Qwen, reversed choices /32 | 14 | 15 | 11 | 14 |
| Qwen, correct in both orders /32 | 2 | 7 | 4 | 2 |
| GPT, written decisions /16 criteria | 13 | 15 | 15 | 14 |

The entire four-point GPT deficit in C came from returning `CA BA` instead of `CABA` on debugging. All variants returned the same correct block IDs on the structured benchmark, but used commas or spaces between them. Neither difference supports a reasoning improvement. The closed-choice GPT baseline was already at the ceiling.

Qwen selected the same underlying option in both orders on only 5, 8, 7 and 4 cases respectively out of 32. English alone scored highest both times. C beat A in the first order but fell behind it in the second. D also reversed direction against C. The short-prompt results are too sensitive to option position to recommend extra analogies or claim a reliable quotation benefit. All 256 individual replies followed the one-letter format.

Keep the specific engineering applications. Readers who prefer the cultural references can retain C. For small models under tight context budgets, try B first. This comparison supplies no evidence that any of the wording changes affect network safety.

### Writing and scope

The four answers in C met 15 of 16 content criteria and all four word limits. A met 13 criteria, B met 15 and D met 14. B exceeded one word limit. These are small differences on one grading pass. All four arms expanded “Windows was not measured” to an assertion about every other platform. We added a [specific editing rule](rule.txt) and compared it with the previous wording on [five new tasks](scope.txt). The first four name one untested case. The fifth explicitly excludes all other drivers. X omits the rule and Y includes it. Order alternates XY and YX. Check whether a reply broadens the exclusion or discards the explicit universal exclusion in the control.

Both variants preserved the scope on all five new prompts. Finally we replayed the original task as a diagnostic control (index 0, Y then X). Y correctly restricted the exclusion to Windows. X again added other platforms. This supports keeping the concrete example as a regression reminder. It does not show a general improvement on unseen writing tasks.

### Prompt cost

The eight GPT batches used 105,865 / 104,888 / 105,693 / 105,798 input tokens in A–D order. Each arm included 73,728 cached input tokens. The paired quotations added about 101 input tokens per request over B, including the skill quotation. C used about 22 fewer input tokens per request than A. This measures loaded roles and skills, not the cost of merely listing a catalog.

Batch wall seconds were 41.76 / 48.86 / 42.58 / 39.54 on GPT and 85.12 / 73.74 / 88.66 / 89.53 on Qwen. GPT output totals were 322 / 263 / 325 / 308 tokens. The second phase used shorter prompts for Qwen and longer answers for GPT. Keep their usage separate. All totals are available from the replay scripts.

## Follow-ups and scoring

The original test required exactly four letters per prompt. A malformed answer loses all four decisions in strict scoring. After seeing a space in a GPT response we also computed a sensitivity score that removes whitespace alone. We did not infer answers from prose.

Qwen failed the batch format in all 32 sessions. We then tried one question per request with just the role and skill openings. The follow-up changes both prompt length and grouping, so it cannot isolate why formatting failed. Its scores must stay separate from the full-prompt scores.

The GPT batch left little room to improve. We added [four structured tasks](work.json) without choices. Each requires a JSON array. We count complete arrays and correct top-level fields, with a nested array worth one field. The first prompt allowed a string of block numbers without specifying the separator. We report literal JSON equality and a separate comparison ignoring spaces and commas in that field. A listed timeout counts as scheduled but incomplete. All questions, answers and grading choices are now public regression fixtures.

We added a sensitivity check because D was the correct letter in 12 of 32 cases and was often selected. We reversed each option list and rescored it against the corresponding key, keeping the question, opening and sampling settings fixed. An answer counts as stable only if it picks the same underlying choice after the reversal. Both orders use the same questions. Treat them as paired observations.

For [written decisions](judgment.json), we set four content criteria per request before collecting answers. One reviewer graded shuffled responses with arm labels withheld. A 1 in [marks.tsv](results/marks.tsv) means the answer met the corresponding criterion in order. Length uses whitespace-delimited words and is reported separately. This is a single editorial judgment. Replay checks the arithmetic, not agreement between reviewers.

## Replay

Run the cue commands in the [evaluation index](../README.md#replay-without-a-model). Each saved JSON line contains a reply, model, wall seconds and token counts in the order input, output, cached input. The input figure includes cached tokens. Codex counts include its system prompt. Local and hosted totals are not directly comparable. Local trials overlapped with other work, so timing is diagnostic only.

## Collect new observations

Arm A reads the eight saved role and skill combinations without Git history. The other arms read the current files and omit the later scope rule to preserve the original comparison. Pin the checkout for comparisons. Later edits to roles or skills can change B–D from the original collection. Record the revision, CLI version and local model file. Supply new output paths. Each command creates its file exclusively.

```sh
python3 evaluations/cues/run.py /tmp/decisions.jsonl --collect codex
python3 evaluations/cues/work.py /tmp/structured.jsonl --collect
python3 evaluations/cues/run.py /tmp/batches.jsonl --collect local
python3 evaluations/cues/single.py /tmp/separate.jsonl --collect
python3 evaluations/cues/single.py /tmp/reversed.jsonl --collect --reverse
python3 evaluations/cues/judgment.py /tmp/decisions-written.jsonl --collect
python3 evaluations/cues/scope.py /tmp/scope.jsonl --collect
```

For a new written comparison, grade the shuffled output before reading the labeled JSONL. Record the row number, four binary marks and a reason separated by tabs. Never reuse the saved grades for new replies.

Codex CLI 0.177.4 ran GPT-5.6 Sol at low reasoning in ephemeral read-only sessions. The runner requires an existing file-based Codex login. It links the login into a temporary Codex home, skips user configuration and rejects tool calls. An isolated preflight reported four built-in skills and no project instructions. Both engines received the role and skill as user prompt text, without native profile activation.

Local runs used Qwen3.5-2B Q4_K_M on CPU, temperature zero, thinking disabled. The staged llama.cpp build directory identified revision `4e97ac86`, but its executable reported an unknown build commit. Start the corresponding server in a separate terminal with the matching GGUF file in `MODEL`. Batch and single requests use different ports.

```sh
llama-server -m "$MODEL" -t 8 -np 1 -c 8192 --reasoning off --host 127.0.0.1 --port 18473 --cache-ram 0
llama-server -m "$MODEL" -t 5 -np 1 -c 2048 --reasoning off --host 127.0.0.1 --port 18474 --cache-ram 0
```
