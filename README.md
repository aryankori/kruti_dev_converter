# Kruti Dev to Unicode Converter

Converts Hindi text typed in the Kruti Dev 010 font to Unicode (Devanagari), offline, from the command line or Python. It also converts chosen columns in CSV and Excel files.

[![Tests](https://github.com/aryankori/kruti_dev_converter/actions/workflows/tests.yml/badge.svg)](https://github.com/aryankori/kruti_dev_converter/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> **Experimental.** The mapping table is partial and has not been checked against every Kruti Dev font variant. Review the result before using it in official, legal, financial or archival records.

## Quickstart

No clone needed. With [uv](https://docs.astral.sh/uv/) installed:

```sh
uvx --from git+https://github.com/aryankori/kruti_dev_converter kruti-dev-convert "Hkkjr"
```

```text
भारत
```

## Why it exists

Kruti Dev (कृतिदेव) is an old Hindi font that stores Latin characters and only draws them as Hindi. The word भारत is really saved as `Hkkjr`. Without the font the text is unreadable, and even with it you cannot search, sort or copy it as Hindi. Many old Hindi documents and spreadsheets are still in this form. This tool turns that text into real Unicode Hindi on your own computer, so nothing has to be pasted into a website.

## Install

Requirements: Python 3.10 or newer.

```sh
git clone https://github.com/aryankori/kruti_dev_converter.git
cd kruti_dev_converter
python -m pip install .
```

For Excel (XLSX) files, install the extra dependency:

```sh
python -m pip install ".[spreadsheet]"
```

## Usage

### Text

```sh
kruti-dev-convert "Hkkjr ,d fo'kky ns'k gS"
```

```text
भारत एक विशाल देश है
```

With no text argument, the command reads from standard input.

### Python

```python
from kruti_dev_converter import kruti_to_unicode

print(kruti_to_unicode("Hkkjr"))  # भारत
```

### CSV columns

Given `legacy.csv`:

```text
id,Hindi Name,amount
1,Hkkjr,250
2,dke,90
```

```sh
kruti-dev-convert --csv --input legacy.csv --output unicode.csv --column "Hindi Name"
```

`unicode.csv` then holds:

```text
id,Hindi Name,amount
1,भारत,250
2,काम,90
```

Column names are exact and case-sensitive. Repeat `--column` to convert more than one. Use `--input-encoding` if the file is not UTF-8, and `--delimiter` for another separator. Quoting and line endings can change in the output file.

### Excel columns

```sh
kruti-dev-convert --xlsx --input legacy.xlsx --output unicode.xlsx --sheet "Sheet1" --column "Hindi Name"
```

Only text cells below the header row are converted. Numbers, blanks, formulas and other columns stay as they are. Macros, external links and some advanced Excel features may not survive, so check the output in Excel.

The input file is never changed, and an existing output file is only replaced if you add `--overwrite`.

## What it covers

| Format or encoding | Support |
|---|---|
| Kruti Dev 010 | Partial mapping, experimental |
| Plain text, CSV columns, XLSX columns | Yes |
| Word documents (DOCX) with formatting kept | No |
| Scans and images (OCR) | No |
| DevLys, Chanakya, 4C Gandhi | No |
| Unicode back to Kruti Dev | No |

The tool cannot prove that text is Kruti Dev, because the encoding uses ordinary Latin letters. Only convert text that you know is Kruti Dev.

## Before you use it on real records

1. Keep an untouched copy of every original file.
2. Compare names, dates, quantities and amounts after conversion.
3. A run without errors does not prove that the Hindi is correct.
4. Do not post private or government records in public issues. Use made-up examples.

## Project structure

```text
src/kruti_dev_converter/mappings.py      Kruti Dev 010 to Unicode table
src/kruti_dev_converter/converter.py     conversion and character reordering
src/kruti_dev_converter/spreadsheets.py  CSV and XLSX columns
src/kruti_dev_converter/detection.py     rough check for Kruti Dev-like text
src/kruti_dev_converter/cli.py           the kruti-dev-convert command
tests/                                   tests
examples/                                a short Python example
docs/                                    algorithm, limits, mapping checks
```

## Tests

```sh
uv sync --locked --all-extras
uv run --locked python -m unittest discover -s tests -v
```

## Tech stack

- Python 3.10 or newer, with no required dependencies
- openpyxl for XLSX files (optional)
- uv for the development environment, GitHub Actions for tests

## Status

experiment. Common words and sentences convert correctly, and the mapping table is still being checked. See [mapping validation](docs/mapping-validation.md), [algorithm](docs/algorithm.md) and [limitations](docs/limitations.md).

Found a word that converts wrongly? Open an issue with a short sample that is not private, the Hindi you expected, and the output you got.

## Licence

MIT, see [LICENSE](LICENSE).
