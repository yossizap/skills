# PCB decision checks

Run `python3 evaluations/pcb/score.py` offline. Columns give the study, workflow, skill supplied (0 or 1), exact answer match and input/output tokens. For new paired trials run `python3.11 evaluations/pcb/trial.py fresh.jsonl` with an authenticated Codex CLI. This uses account quota. The four cases alternate which condition comes first. Each starts a separate GPT-5.6 Sol low session without tools. Only the assisted condition gets the relevant skill text.

The pilot used the initial floorplan procedure before adding trial routing. Its last question asked “Opens drop from 10 to 7. Protected pair split. Coverage missing. Aggregate status (0 pass 1 fail 2 unknown)? Signed open delta after minus before? Full projected coverage from isolated same-net fill. Is source connectivity established (1 yes 0 no)?” Both responses supplied four integers. The revision enumerates three fields. These repeated questions measure instruction following and short decisions. They do not measure discovery, CAD edits or engineering sign-off.

For the separate offline verifier run `python3 -m unittest discover -s tests -p test_pcb_report.py`. The fixture builds local records, changes one fact at a time and checks the process exit status and JSON. It supplies the validator conclusions. It cannot detect a dishonest or mistaken validator.
