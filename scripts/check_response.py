#!/usr/bin/env python3
"""Check each UTF-8 response field independently, offline and without edits."""

import argparse
import re
import sys
from pathlib import Path


# Flag explicit author notes without treating [1], [A] or LaTeX as placeholders.
MARKER = re.compile(
    r"\b(?:TODO|FIXME|TBD)\b|\[(?:待补(?:充)?|待确认|待核实|填入|"
    r"insert\b|add result\b|citation needed\b)[^\]\n]*\]|\{\{[^{}\n]+\}\}",
    re.IGNORECASE,
)


def measures(text):
    return {
        "chars": len(text),
        "utf16": len(text.encode("utf-16-le")) // 2,
        "bytes": len(text.encode("utf-8")),
        "words": len(text.split()),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help="One file per submission field")
    parser.add_argument("--unit", choices=["chars", "utf16", "bytes", "words"],
                        default="chars", help="Limit unit (words uses whitespace splitting)")
    parser.add_argument("--limit", type=int, help="Nonnegative maximum per field")
    args = parser.parse_args()
    if args.limit is not None and args.limit < 0:
        parser.error("--limit must be nonnegative")

    status = 0
    for path in args.files:
        try:
            # Preserve CRLF, final newline, spaces and any BOM in the source.
            text = path.read_bytes().decode("utf-8")
        except (OSError, UnicodeError) as exc:
            print(f"{path}: {exc}", file=sys.stderr)
            status = 2
            continue
        sizes = measures(text)
        print(f"{path}  " + "  ".join(f"{k}={v}" for k, v in sizes.items()))
        issues = []
        if args.limit is not None:
            left = args.limit - sizes[args.unit]
            if left < 0:
                issues.append(f"over by {-left} {args.unit}")
            else:
                print(f"  remaining: {left} {args.unit}")
        if not text.lstrip("\ufeff").strip():
            issues.append("empty field")
        for line_no, line in enumerate(text.splitlines(), 1):
            if MARKER.search(line):
                issues.append(f"line {line_no}: possible unfinished author note")
        for issue in issues:
            print(f"  check: {issue}")
        if issues:
            status = max(status, 1)
    return status


if __name__ == "__main__":
    sys.exit(main())
