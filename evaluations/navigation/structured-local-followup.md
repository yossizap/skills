# Structured navigation follow-up

Four fresh local Qwen3.5-9B Q4_K_M calls repeated only the adapted `audio` and
`gate` six-claim tasks. Task source revisions, role and skill hashes, arm order
(`audio` rg then Zoekt; `gate` Zoekt then rg), temperature 0, eight-decision
limit, 4096 response-token limit, and 512 thinking-token budget matched the
earlier pilot. All four saw thinking, finished without truncation, and used a
JSON schema requiring six typed 0/1 facts, an explanation, and citations at
final. The [compact results](structured-local-followup.jsonl) replay without
private paths, reasoning, or raw tool output.

| Case | Search | Typed facts | Owner read | Observed citation | Index queried/with hits | Model calls | Input/output tokens | Seconds |
| --- | --- | ---: | :---: | :---: | ---: | ---: | ---: | ---: |
| audio | rg | 4/6 | Y | Y | 0/0 | 8 | 16360/2508 | 53.4 |
| audio | Zoekt | 4/6 | Y | Y | 1/0 | 8 | 16360/2508 | 63.0 |
| gate | Zoekt | 6/6 | Y | N | 2/2 | 8 | 29453/2030 | 62.7 |
| gate | rg | 6/6 | N | Y | 0/0 | 8 | 30258/1779 | 50.9 |

The audio facts were `[0,0,1,1,1,0]`, against key `[0,1,0,1,1,0]`. Both
answers described compact's 40000 µs last completion as meeting its deadline
but put `0` in that fact position. They also marked vector parity as proven
from a row whose `parity_run` points to reference. The exact paired answers
and token counts suggest the backend did not change these mistakes. The
indexed audio arm executed one successful search with zero hits because it
again sent regex alternation in literal mode; file listing and reads still
found the source.

The gate fact arrays matched all six expected bits, but **neither explanation
is a supported trace**. Independent Icarus observation after words 2, 3, 6,
and 7 gave `(wr_addr, wr_head_addr)` of `(2,0)`, `(3,3)`, `(3,3)`, and `(4,4)`;
word 3 enqueued address 2, word 6's error suppressed its enqueue, and word 7
enqueued address 3. The rg answer claimed the head advances on every accepted
word and described the pre-error write address incorrectly. Its citations
appeared in search hits, but it never completed a source read: four requests
for 200 lines failed the then-current 100-line limit. The Zoekt arm eventually
read only early lines, not the decisive pointer logic; it said word 3 was not
last despite the task input and cited a range `:160-167` rather than an
observed `path:line`. The 6/6 bit scores therefore show correct labels with
unsupported or contradictory reasons, not successful gate analysis.

The measured follow-up guide had SHA-256
`8107d129930ec86aa6177553f1fba0a095eea2ef272d8314c6e7d57af3e2facd`.
Its examples used `private` and `compact`, actual words in the audio task.
That overlap is a prompt confound. This is the exact measured guide text:

```text
Use one JSON action per turn. Read-only tools:
files(pattern="*") lists available source files; a filename substring also works.
search(mode="literal",pattern="private",path="."), search(mode="regex",pattern="private|compact"),
or search(mode="terms",terms=["private","compact"]) for OR over literal terms.
read(path,start,count) returns complete numbered source lines; calculate(a,op,b) uses integer arithmetic.
Search returns at most 30 line-numbered hits, read at most 100 lines, each within a 4 KB output budget.
If a search has no matches, inspect the hint and try one literal or list files; do not infer an empty tree.
Finish with final(facts=[six 0/1 integers in claim order],explanation="...",citations=["path:line",...]).
Cite only observed source lines and separate unsupported claims. You have at most eight decisions
including final. The eighth decision is forced to final. Source is read-only and offline.
```

After these calls, the reusable harness changed its default examples to
`alpha` and `beta`, removed an unsupported "Files exist" statement from
zero-hit feedback, and capped oversized reads at 100 lines with a truthful
next-line hint. It also warns on an unchanged repeated read. These changes
were **not** used by the four measured calls. The original pilot's public
replay still passes. No further inference was run after the changes.

Replay the typed fact scores without model access:

```sh
python3.11 evaluations/navigation/structured_local.py \
  --out evaluations/navigation/structured-local-followup.jsonl --replay
```

The follow-up changes search behavior and answer format together, so its
results cannot isolate an effect of either change. Each arm has one attempt.
