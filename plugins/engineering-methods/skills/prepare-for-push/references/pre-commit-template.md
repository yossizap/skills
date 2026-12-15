# Optional pre-commit pre-push hook

Use this only when the repository already uses pre-commit and has a stable, offline-capable check command. Replace the example entry with that command. `repo: local` with `language: system` runs the repository's environment and does not fetch a hook package. `always_run` and `pass_filenames: false` are appropriate for a whole-repository check. The example below uses this collection's existing validator:

```yaml
repos:
  - repo: local
    hooks:
      - id: repository-validation
        name: repository validation
        entry: python3 scripts/validate-skills.py
        language: system
        stages: [pre-push]
        always_run: true
        pass_filenames: false
```

Check that the entry exists, exits nonzero on failure, and works with the environment available at push time. Run it directly first. If pre-commit is already available, `pre-commit run repository-validation --hook-stage pre-push --files .pre-commit-config.yaml` can exercise the always-run configuration without installing a Git hook. Use an isolated checkout if the command can write files. Installing the hook is a separate user choice. This hook does not inspect all outgoing commits unless its entry explicitly does so.
