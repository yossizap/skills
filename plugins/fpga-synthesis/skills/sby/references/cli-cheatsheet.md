# SBY invocation

Use `sby --help` for the chosen release. `sby design.sby TASK` selects a task. `-d DIR` sets a single-task work directory; `--prefix DIR` sets a prefix for task work directories. `-f` removes existing results. `-t` uses temporary work, `-T TASK` adds a task, `--yosys PATH` and `--smtbmc PATH` select executables. Current upstream configuration inspection is `--dumpcfg` and task inspection is `--dumptasks`. Modes are `bmc`, `prove`, `cover` and supported `live` flows; there is no general `equiv` mode.

PASS means the configured proof or bounded check completed. Cover witnesses have their own reachability meaning. FAIL, UNKNOWN, ERROR and timeout require their actual status and logs; do not mask nonzero exits.
