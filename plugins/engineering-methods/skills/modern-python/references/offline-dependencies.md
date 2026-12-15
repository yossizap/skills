# Offline dependencies, uv and standalone scripts

Use the maintained environment manager and interpreter. For uv-managed projects, `uv sync --locked --offline` checks that the lock does not need updating and uses staged/cache assets. `--frozen` uses the existing lock without verifying its freshness; it is not the same consistency check. Missing packages, source-build prerequisites or a missing interpreter remain unavailable even with an existing lockfile. Avoid silently downloading Python; use explicit locally available interpreters and the runner's supported no-download settings.

A wheelhouse or internal index must include the target Python/platform and any source-build backend/dependencies. Lockfile equality is not proof that the native extension was built with matching ABI/toolchain options.

PEP 723 metadata can make a standalone dependency-bearing script reproducible when the chosen runner supports it. It can also trigger resolution/downloads. For an offline installed tool, a maintained environment or packaged entry point may fit better. Plain scripts that need only the standard library do not need a new project or dependency manager.
