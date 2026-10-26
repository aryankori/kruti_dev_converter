# Kruti Dev Converter

[![Tests](https://github.com/aryankori/kruti_dev_converter/actions/workflows/tests.yml/badge.svg)](https://github.com/aryankori/kruti_dev_converter/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Convert explicitly identified **Kruti Dev 010** legacy text into Unicode Devanagari using Python. The project is offline-first and dependency-light, with a reusable library and a command-line interface.

> **Status: early development (0.1.0).** The mapping table and edge-case coverage are not yet independently verified as exhaustive. Review converted output against the original source before using it in official, legal, financial, or archival records.

## Why this exists

Older Hindi documents can contain legacy font-encoded text that is difficult to search, copy between systems, index, or analyze as Unicode. This project aims to provide a small, inspectable conversion engine that developers can reuse in data-cleaning and document-recovery workflows.

## Features

- Converts the currently implemented Kruti Dev 010 token table to Unicode Devanagari.
- Reorders short-i matra and reph patterns handled by the current algorithm.
- Provides a Python API and a CLI for text, files, and standard input/output.
- Runs locally without network access at conversion time.
- Preserves unknown characters rather than deleting them.
- Includes tests and a best-effort detection helper.

## Installation

Python 3.10 or newer is required.

    python -m pip install .

For development and tests:

    python -m pip install -e ".[dev]"
    python -m unittest discover -s tests -v

The package currently has no third-party runtime dependencies.

## Command line

Convert a quoted string:

    kruti-dev-convert "Hkkjr"
    # भारत

Convert a text file to a new UTF-8 file:

    kruti-dev-convert --input legacy.txt --output unicode.txt

Use standard input/output in a pipeline:

    printf 'Hkkjr' | kruti-dev-convert

Input files are read as UTF-8 containing legacy key characters. Keep the original and write to a separate output path.

To inspect the detection heuristic without converting:

    kruti-dev-convert --input legacy.txt --check-encoding

Detection is only a hint. Because Kruti Dev reuses ordinary Latin characters, a heuristic cannot reliably distinguish all legacy strings from English.

## Python API

    from kruti_dev_converter import kruti_to_unicode, looks_like_kruti

    print(kruti_to_unicode("Hkkjr"))  # भारत

    # Heuristic only; not proof of the input encoding.
    print(looks_like_kruti("lkekU;"))

## Not supported yet

- Word documents with formatting preservation.
- Excel workbooks or automatic identification of legacy-encoded cells.
- OCR for scanned documents or images.
- Guaranteed coverage of all Kruti Dev font revisions, custom glyphs, and unusual ligatures.
- Automatic encoding confirmation.

CSV, Excel, DOCX, and PDF integrations should be separate features with dedicated fixtures and data-preservation tests, rather than applying a text converter blindly to every cell or paragraph.

## Data safety

1. Keep an untouched copy of the original document.
2. Confirm the source text is actually Kruti Dev 010 before converting it.
3. Compare the output with the original, especially names, dates, quantities, and financial values.
4. Do not treat successful execution as proof of linguistic accuracy.
5. Do not upload sensitive administrative records to public issues or tests. Use synthetic or appropriately redacted examples.

## Contributing

Bug reports and tested mapping examples are welcome. Include the source font if known, a short non-sensitive input example, the expected Unicode output and how it was verified, and the actual output from the converter.

See docs/supported-encodings.md and docs/algorithm.md.

## License

The project is released under the MIT License. See LICENSE. Please open an issue if you identify mapping data whose provenance or attribution needs clarification.
