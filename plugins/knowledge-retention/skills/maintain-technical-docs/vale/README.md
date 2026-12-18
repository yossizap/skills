# Offline prose review

Run the helper from the project directory with explicit Markdown paths. For Codex with the default installation use

```sh
python3 ~/.codex/skills/maintain-technical-docs/scripts/check_prose.py README.md docs/setup.md
```

On other hosts use the same script under the installed skill directory. Add `--json` for structured results. Use a local native Vale executable on PATH or set `VALE_BIN` to its full path. Tested with Vale 3.13.0. The helper can use an already downloaded native binary in the Python vale package. It skips download launchers. No package sync, network service, global settings or project configuration is required.

Review the proposed changes by hand. Check repeated words, filler, long expressions and term spelling against the original line. Each repeated spelling suggestion appears once per file with its first line and count. Preserve quoted UI labels, product names, identifiers, intentional examples and domain terminology. A valid term can still be wrong in context.

Select authored files only. The helper copies Markdown into a temporary directory, skips symlinks, common license filenames, generated headers and common archive, vendor and reference directories. It suppresses repetition alerts on lines containing Hanzi to avoid flagging Pinyin cues. It cannot identify every imported document. For branch review compare the files with the actual outgoing diff and ignore pre-existing issues.

Findings exit successfully. Missing Vale prints a skip notice on stderr. Invalid input or a failed invocation produces a diagnostic and a nonzero status so callers can distinguish tool failure from clean prose. Neither condition blocks a push. No hook, automatic edit or CI gate is installed.

## Docstrings and commit messages

From the skill directory, pass Python source files or a text file containing a proposed commit message.

```sh
python3 scripts/check_prose.py --kind docstring /path/to/module.py
python3 scripts/check_prose.py --kind commit /path/to/message.txt
```

Use a Python interpreter that parses the target syntax. The helper reads the syntax tree without importing the project. Only module, class, function and method docstrings are eligible. Lines are relative to the starting string literal. Escaped newlines or concatenated literals can shift reported positions. Commit mode reads explicit files without accessing Git history. The common checks apply in both modes. The extra rules for signature narration and vague commit openings apply only in the corresponding mode.

The Markdown filter also skips `docs/refs/` and recognizes a repeated word at the boundary of a bold UI label. Keep the exact label. Read any remaining apparent duplication in context.

Conversation flags references to a prior chat or a project phase acting as the author. Commit also flags vague review and phase subjects. Keep meaningful protocol phases, decision records and real contributor attribution. Inspect actual Git trailers separately. Vale cannot infer authorship.
