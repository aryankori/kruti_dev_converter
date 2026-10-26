"""Command-line interface for text, CSV, and optional XLSX conversion."""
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
    parser.add_argument("-i", "--input", type=Path, help="read encoded text, CSV, or XLSX from a file")
    parser.add_argument("-o", "--output", type=Path, help="write converted output to a separate file")
    parser.add_argument("--check-encoding", action="store_true", help="guess whether text looks Kruti-like; heuristic only")
    parser.add_argument("--csv", action="store_true", help="convert explicitly selected CSV columns")
    parser.add_argument("--xlsx", action="store_true", help="convert explicitly selected XLSX columns (optional dependency)")
    parser.add_argument("--column", action="append", default=[], help="exact column header to convert; repeat to select multiple columns")
    parser.add_argument("--sheet", help="worksheet name for --xlsx (required)")
    parser.add_argument("--header-row", type=int, default=1, help="1-based row containing XLSX column headers (default: 1)")
    parser.add_argument("--delimiter", default=",", help="single-character CSV delimiter (default: comma)")
    parser.add_argument("--input-encoding", default="utf-8-sig", help="CSV input encoding (default: utf-8-sig)")
    parser.add_argument("--overwrite", action="store_true", help="replace an existing output file; original input is never overwritten")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    modes = int(args.csv) + int(args.xlsx)
    if modes > 1:
        print("error: choose only one of --csv or --xlsx", file=sys.stderr)
        return 2
    if modes and (args.input is None or args.output is None):
        print("error: --csv/--xlsx require both --input and --output", file=sys.stderr)
        return 2
    if modes and not args.column:
        print("error: select at least one column with --column", file=sys.stderr)
        return 2
    if args.xlsx and not args.sheet:
        print("error: --xlsx requires --sheet", file=sys.stderr)
        return 2
    if args.input is not None and args.text:
        print("error: provide either positional text or --input, not both", file=sys.stderr)
        return 2
    if (args.csv or args.xlsx) and args.check_encoding:
        print("error: --check-encoding is supported for text input, not spreadsheet mode", file=sys.stderr)
        return 2

    if args.csv or args.xlsx:
        try:
            from .spreadsheets import convert_csv, convert_xlsx
            if args.csv:
                rows = convert_csv(args.input, args.output, columns=args.column,
                                   delimiter=args.delimiter, input_encoding=args.input_encoding, overwrite=args.overwrite)
                print(f"Converted selected columns in {rows} CSV data rows to {args.output}", file=sys.stderr)
            else:
                cells = convert_xlsx(args.input, args.output, sheet_name=args.sheet,
                                     columns=args.column, header_row=args.header_row, overwrite=args.overwrite)
                print(f"Converted {cells} text cells in worksheet {args.sheet!r} to {args.output}", file=sys.stderr)
            return 0
        except (OSError, UnicodeError, ValueError, RuntimeError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1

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
            if args.input is not None and args.input.resolve() == args.output.resolve():
                print("error: input and output paths must be different; the original must be preserved", file=sys.stderr)
                return 2
            if args.output.exists() and not args.overwrite:
                print("error: output already exists; pass --overwrite to replace it", file=sys.stderr)
                return 2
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
