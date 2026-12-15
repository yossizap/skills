# Routing results

Codex CLI 0.177.4, GPT-5.6 Sol low, seed 173, skill manifest SHA-256 `6939451d2ba3401dffb2e3dfa2e0c1bafed00e87a956450a5103a564a992b360` (`skills-manifest.json`, 144 entries). Codex exposes 143 of the 144 collection skills. The extra Claude workflow is excluded. Baseline and candidate use the same available skills. The intervention is the short project instruction file. Selection runs precede edits to on-demand skill bodies and global installation.

| Paired selection trial | Baseline | Guided | Fixed | Newly missed |
|---|---:|---:|---:|---:|
| [First guidance](first.md), unseen main set | 143/160 | 150/160 | 13 | 6 |
| [Revised guidance](revision.md), same main set | 142/160 | 153/160 | 13 | 2 |
| Revised guidance, new challenge excluding one repeat | 43/47 | 46/47 | 3 | 0 |

After the first trial we clarified existing data versus running comparisons, sizing versus units, debugger versus contention, CPU dispatch, generated diagrams and lesson capture. The second main result is a regression check on seen requests. Compare each condition within its own pair. Baseline variation itself shows that individual choices can change.

On the second main run the revised guidance lost a08 (statistical inference) and a64 (contract evolution). Numeric accuracy still overlaps exact arithmetic and benchmarking. The fresh miss was challenge33, where authoring was selected over extracting a completed session workflow. Retain these misses in the score. All 23 distinct trivial controls chose NONE under both conditions. Office equivalents are normalized, so this cannot establish which provider wins.

[Per-call usage](usage.tsv) includes cached input within total input. The revised main run used 172,212 versus 176,380 input tokens across ten calls per condition, an average increase of 417 per call. Summed call durations were 122.82 versus 125.67 seconds, output tokens 3,387 versus 2,926. Challenge durations were 35.69 versus 33.24 seconds. Concurrent runs and changing caches make latency differences descriptive only. Only three challenge batches were observed. These results support a routing preference, without establishing a general success rate or cost savings.

See [first predictions](first.tsv), [revised predictions](revision.tsv), [challenge predictions](challenge.tsv) and the [reproduction guide](../README.md).
