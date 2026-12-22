"""Example direct dependency contract for a small Python package."""

import ast
from pathlib import Path
import sys


def violations(package):
    core = package / "core"
    sources = list(core.rglob("*.py"))
    if not sources:
        raise ValueError("expected Python files in core/")
    for path in sorted(sources):
        tree = ast.parse(path.read_bytes(), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom):
                parts = list(path.parent.relative_to(package.parent).parts)
                if node.level > len(parts):
                    raise ValueError("relative import beyond package")
                prefix = parts[: len(parts) + 1 - node.level] if node.level else []
                if node.module:
                    prefix.append(node.module)
                names = [".".join(prefix + [a.name]) for a in node.names]
            else:
                continue
            for name in names:
                if name.split(".")[:2] in (
                    [package.name, "cli"],
                    [package.name, "views"],
                ):
                    yield f"{path}:{node.lineno}: {name}"


if __name__ == "__main__":
    errors = list(violations(Path(sys.argv[1]).resolve()))
    for message in errors:
        print(message)
    sys.exit(bool(errors))
