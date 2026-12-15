# sv2v invocation

Use `sv2v --help` for the selected release. Pass all compilation-unit files in order. `-D NAME=VALUE`, `-I DIR`, `-y DIR`, `--top NAME`, stdout redirection and `-w out.v` are common options. `-E` selects excluded conversions, not input extensions. Upstream's documented CLI has no generic `-f` file-list flag. `--siloed` isolates preprocessing macro scopes; `--write=adjacent` writes adjacent outputs. See the staged upstream README for exact syntax.
