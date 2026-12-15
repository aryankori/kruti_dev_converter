# Kruti Dev Converter

[![Tests](https://github.com/aryankori/kruti_dev_converter/actions/workflows/tests.yml/badge.svg)](https://github.com/aryankori/kruti_dev_converter/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An offline-first Python toolkit for converting explicitly identified **Kruti Dev 010** text into Unicode Devanagari. It includes a reusable API, a command-line tool, and opt-in conversion of selected CSV or XLSX columns.

> **Status: experimental.** The mapping table is partial and has not been verified against every historical Kruti Dev font variant. Review results before using them in official, legal, financial, or archival records.

## Why it exists

Legacy Hindi text encoded through a font-specific mapping can be difficult to search, index, copy, and analyze as Unicode. This project provides an inspectable conversion engine for data-cleaning and document-recovery workflows.

## Install

Python 3.10 or newer is required. For the locked development environment, install
[`uv`](https://docs.astral.sh/uv/) and run:

    uv sync --locked --all-extras

This creates a local `.venv` using the Python version in `.python-version` and
installs the spreadsheet and development extras. Run the CLI and tests with
`uv run --locked`:

    uv run --locked kruti-dev-convert "Hkkjr"
    uv run --locked python -m unittest discover -s tests -v

For a regular pip install without the development environment:

    python -m pip install .

For XLSX support, install the optional dependency:

    python -m pip install '.[spreadsheet]'

To run the tests:

    PYTHONPATH=src python -m unittest discover -s tests -v

## Convert text

    kruti-dev-convert "Hkkjr"
    # भारत

Python API:

    from kruti_dev_converter import kruti_to_unicode
    print(kruti_to_unicode("Hkkjr"))  # भारत

The converter does not prove an input is Kruti Dev. Characters used by the legacy encoding overlap with ordinary Latin text, so only convert text whose encoding you have confirmed.

## Convert selected CSV columns

The first row must contain unique column headers. Column names are exact and case-sensitive.

    kruti-dev-convert --csv --input legacy.csv --output unicode.csv --column "Hindi Name"

Multiple selected columns can be supplied by repeating --column. CSV input defaults to UTF-8 with BOM support; use --input-encoding for another known encoding. You may set a one-character separator with --delimiter.

The output is a separate UTF-8 CSV. It is re-serialized, so quoting and line endings can change even where cell values do not. The original is never overwritten in place.

## Convert selected XLSX columns

    kruti-dev-convert --xlsx --input legacy.xlsx --output unicode.xlsx --sheet "Sheet1" --column "Hindi Name"

Only selected **string** cells below the specified header row are converted. Numeric values, blanks, formulas, and unselected columns are left alone. Formatting is generally preserved by openpyxl, but all advanced Excel features, macros, external links, and workbook extensions are not guaranteed. Review the output in Excel before relying on it.

The tool refuses to replace an existing output unless you explicitly add --overwrite. The input and output path must always differ.

## Current scope

- Kruti Dev 010: experimental / partial mapping coverage.
- CSV: selected columns only.
- XLSX: selected string cells in a named worksheet; optional openpyxl dependency.
- DOCX formatting-preserving conversion: not implemented.
- OCR for scans or images: not implemented.
- DevLys, Chanakya, 4C Gandhi, and reverse conversion: not implemented.

## Data safety

1. Keep an untouched copy of every original file.
2. Confirm the source encoding before conversion.
3. Compare output for names, dates, quantities, and financial values.
4. Treat successful execution as proof only that the process ran, not that the Hindi is correct.
5. Do not upload sensitive government records to public issues or test fixtures. Use synthetic or properly redacted examples.

## Mapping validation and contributions

See docs/mapping-validation.md, docs/algorithm.md, and docs/limitations.md.

Bug reports should include the source font, a short non-sensitive sample, expected Unicode text and how it was verified, and the actual output. Mapping examples from a verified document are more valuable than guessed additions.

## License

MIT. See LICENSE. The mapping table is still being validated; please flag any provenance or attribution issue before contributing external data.
