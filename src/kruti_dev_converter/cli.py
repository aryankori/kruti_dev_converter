"""Command-line interface for text-file and stdin conversion."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .converter import kruti_to_unicode


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="kruti-dev-convert",
        description=(
            "Convert explicitly identified Kruti Dev 010 text to Unicode "
            "Devanagari. This tool does not auto-detect the input encoding."
        ),
    )
    parser.add_argument("text", nargs="*", help="text to convert; when omitted, read UTF-8 text from stdin")
    parser.add_argument("-i", "--input", type=Path, help="read encoded text from a file")
    parser.add_argument("-o", "--output", type=Path, help="write output to this file")
    parser.add_argument(
        "--check-encoding", action="store_true",
        help="print a heuristic Kruti-like guess and exit without converting",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.input is not None and args.text:
        print("error: provide either positional text or --input, not both", file=sys.stderr)
        return 2
    try:
        if args.input is not None:
            source = args.input.read_text(encoding="utf-8")
        elif args.text:
            source = " ".join(args.text)
        else:
            source = sys.stdin.read()
    except (OSError, UnicodeError) as exc:
        print(f"error: could not read input: {exc}", file=sys.stderr)
        return 1

    if args.check_encoding:
        from .detection import looks_like_kruti
        print("likely Kruti-like" if looks_like_kruti(source) else "not confidently identified as Kruti-like")
        return 0

    result = kruti_to_unicode(source)
    try:
        if args.output is not None:
            args.output.write_text(result, encoding="utf-8", newline="")
        else:
            sys.stdout.write(result)
            if result and not result.endswith("\n"):
                sys.stdout.write("\n")
    except (OSError, UnicodeError) as exc:
        print(f"error: could not write output: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
