# Yosys invocation

Check `yosys -V`, `yosys -h` and `help COMMAND` in the selected runtime.

- `-p COMMANDS` runs commands; `-s FILE` runs a script.
- `-l FILE` logs output; `-L FILE` uses line-buffered logging.
- `-T` suppresses the footer; it does not produce an error backtrace.
- `-t` adds timestamps.
- `-D NAME=VALUE` supplies a frontend define; `-E FILE` writes dependencies.
- `-h COMMAND` prints command help; `-m MODULE` loads an available plugin.

Frontend/plugins, target-family support and extra flags depend on the selected build. Use `help read_slang` before choosing slang, and inspect its file/file-list syntax.
