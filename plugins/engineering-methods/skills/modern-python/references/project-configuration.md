# Python configuration decisions

Derive requires-python and tool target versions from supported runtime/CI/deployment. Keep the selected build backend and package discovery unless changing packaging is the task. Separate package metadata, runtime dependencies, optional extras and development groups. Verify the installed CLI/module from outside the source directory when packaging changes.

For an existing Ruff setup, use the configured rules/ignores and target-version. `ruff check <scope>` and `ruff format --check <scope>` have different purposes. Do not enable ALL rules or reformat unrelated files merely to add one check. Type-checker stubs/configuration and import paths are part of reproducibility; changing mypy/pyright/ty can change diagnostics and needs its own migration scope.

For a new project, choose the smallest build/test/lint configuration that serves its runtime and maintenance needs. Preserve environment-marker and native-extension requirements. A wheel building on the host does not establish compatibility with the target Python or system libraries.
