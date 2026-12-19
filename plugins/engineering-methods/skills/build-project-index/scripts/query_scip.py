#!/usr/bin/env python3
"""Print bounded SCIP symbol candidates, occurrences and relationships."""

import argparse
import json
import subprocess
from pathlib import Path


def field(value, *names, default=None):
    for name in names:
        if name in value:
            return value[name]
    return default


def records(index):
    for document in field(index, "documents", "Documents", default=[]):
        path = field(document, "relative_path", "relativePath", "RelativePath")
        if not path:
            continue
        for occurrence in field(document, "occurrences", "Occurrences", default=[]):
            symbol = field(occurrence, "symbol", "Symbol")
            if not symbol:
                continue
            position = field(occurrence, "range", "Range", default=[])
            if not position:
                typed = field(
                    occurrence,
                    "single_line_range",
                    "singleLineRange",
                    "SingleLineRange",
                )
                if typed is None:
                    typed = field(
                        occurrence,
                        "multi_line_range",
                        "multiLineRange",
                        "MultiLineRange",
                    )
                line = (
                    field(typed, "start_line", "startLine", "StartLine", default=0)
                    if typed is not None
                    else None
                )
            else:
                line = position[0]
            roles = field(
                occurrence, "symbol_roles", "symbolRoles", "SymbolRoles", default=0
            )
            yield symbol, path, (line + 1 if isinstance(line, int) else "?"), (
                "definition" if roles & 1 else "reference"
            )
        for info in field(document, "symbols", "Symbols", default=[]):
            symbol = field(info, "symbol", "Symbol")
            for relation in field(info, "relationships", "Relationships", default=[]):
                target = field(relation, "symbol", "Symbol")
                if symbol and target:
                    flags = [
                        key
                        for key, names in (
                            (
                                "reference",
                                ("is_reference", "isReference", "IsReference"),
                            ),
                            (
                                "implementation",
                                (
                                    "is_implementation",
                                    "isImplementation",
                                    "IsImplementation",
                                ),
                            ),
                            (
                                "type",
                                (
                                    "is_type_definition",
                                    "isTypeDefinition",
                                    "IsTypeDefinition",
                                ),
                            ),
                            (
                                "definition",
                                ("is_definition", "isDefinition", "IsDefinition"),
                            ),
                        )
                        if field(relation, *names, default=False)
                    ]
                    yield symbol, path, "?", "relationship " + ",".join(
                        flags
                    ) + " -> " + target


def query(index, contains=None, symbol=None, path=None, limit=20):
    if (contains is None) == (symbol is None):
        raise ValueError("choose exactly one of --contains or --symbol")
    if symbol is not None and symbol.startswith("local ") and not path:
        raise ValueError("document-local symbols require --path")
    found = 0
    if contains is not None:
        names = sorted(
            {
                name
                for name, source, _, _ in records(index)
                if contains in name
                and (path is None or source == path)
                and (path is not None or not name.startswith("local "))
            }
        )
        for name in names[:limit]:
            print(name)
        found = len(names)
    else:
        source_path = path
        for name, path, line, kind in records(index):
            if name != symbol or (source_path is not None and path != source_path):
                continue
            if found < limit:
                print(f"{path}:{line} {kind} {name}")
            found += 1
    if found > limit:
        print(f"TRUNCATED: {found - limit} more matches; narrow the query")
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("index", type=Path, help="SCIP binary index or scip print JSON")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--contains", help="list symbol IDs containing this text")
    group.add_argument(
        "--symbol", help="show exact symbol occurrences and relationships"
    )
    parser.add_argument(
        "--path", help="scope to one SCIP document path (required for local symbols)"
    )
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--scip", default="scip", help="scip CLI executable")
    args = parser.parse_args()
    if args.limit < 1 or args.limit > 200:
        parser.error("--limit must be 1..200")
    if args.index.suffix == ".json":
        index = json.loads(args.index.read_text())
    else:
        result = subprocess.run(
            [args.scip, "print", "--json", str(args.index)],
            check=True,
            capture_output=True,
            text=True,
        )
        index = json.loads(result.stdout)
    query(index, args.contains, args.symbol, args.path, args.limit)


if __name__ == "__main__":
    main()
