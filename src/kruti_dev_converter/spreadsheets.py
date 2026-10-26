"""Column-selective, non-destructive CSV and XLSX conversion helpers."""
from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable

from .converter import kruti_to_unicode


def _paths(input_path: str | Path, output_path: str | Path, *, overwrite: bool = False) -> tuple[Path, Path]:
    source = Path(input_path).expanduser()
    output = Path(output_path).expanduser()
    if source.resolve() == output.resolve():
        raise ValueError("input and output paths must differ; preserve the original")
    if not source.is_file():
        raise FileNotFoundError(f"input file does not exist: {source}")
    if output.exists() and not overwrite:
        raise FileExistsError(f"output already exists: {output}; pass overwrite=True to replace it")
    output.parent.mkdir(parents=True, exist_ok=True)
    return source, output


def _indices(headers: list[str], columns: Iterable[str]) -> set[int]:
    requested = list(columns)
    if not requested or any(not name for name in requested):
        raise ValueError("select at least one column by its exact header name")
    if len(requested) != len(set(requested)):
        raise ValueError("a column was selected more than once")
    nonempty = [header for header in headers if header]
    if len(nonempty) != len(set(nonempty)):
        raise ValueError("duplicate column headers found; rename them before conversion")
    missing = [name for name in requested if name not in headers]
    if missing:
        raise ValueError("column header(s) not found: " + ", ".join(repr(x) for x in missing))
    return {headers.index(name) for name in requested}


def convert_csv(
    input_path: str | Path,
    output_path: str | Path,
    *,
    columns: Iterable[str],
    delimiter: str = ",",
    input_encoding: str = "utf-8-sig",
    overwrite: bool = False,
) -> int:
    """Convert selected CSV columns to a separate UTF-8 CSV. Return data-row count."""
    source, output = _paths(input_path, output_path, overwrite=overwrite)
    if len(delimiter) != 1:
        raise ValueError("delimiter must be exactly one character")

    with source.open("r", encoding=input_encoding, newline="") as infile:
        reader = csv.reader(infile, delimiter=delimiter)
        try:
            headers = next(reader)
        except StopIteration as exc:
            raise ValueError("CSV input is empty and has no header row") from exc
        selected = _indices(headers, columns)
        rows_written = 0
        with output.open("w", encoding="utf-8", newline="") as outfile:
            writer = csv.writer(outfile, delimiter=delimiter, lineterminator="\n")
            writer.writerow(headers)
            for row in reader:
                if len(row) < len(headers):
                    row.extend([""] * (len(headers) - len(row)))
                for index in selected:
                    if index < len(row) and row[index]:
                        row[index] = kruti_to_unicode(row[index])
                writer.writerow(row)
                rows_written += 1
    return rows_written


def convert_xlsx(
    input_path: str | Path,
    output_path: str | Path,
    *,
    sheet_name: str,
    columns: Iterable[str],
    header_row: int = 1,
    overwrite: bool = False,
) -> int:
    """Convert selected string cells in an XLSX worksheet to a separate workbook.

    Requires the optional openpyxl dependency. Formulas and non-string values
    are left alone. Advanced Excel extensions and macros are not guaranteed.
    """
    source, output = _paths(input_path, output_path, overwrite=overwrite)
    if source.suffix.lower() != ".xlsx" or output.suffix.lower() != ".xlsx":
        raise ValueError("XLSX conversion requires .xlsx input and output paths")
    if header_row < 1:
        raise ValueError("header_row must be 1 or greater")
    try:
        import openpyxl
    except ImportError as exc:
        raise RuntimeError(
            "XLSX support requires the optional dependency; install with: "
            "python -m pip install 'kruti-dev-converter[spreadsheet]'"
        ) from exc

    workbook = openpyxl.load_workbook(source, data_only=False)
    try:
        if sheet_name not in workbook.sheetnames:
            raise ValueError(f"worksheet not found: {sheet_name!r}")
        sheet = workbook[sheet_name]
        headers = [
            "" if sheet.cell(header_row, col).value is None else str(sheet.cell(header_row, col).value)
            for col in range(1, sheet.max_column + 1)
        ]
        while headers and not headers[-1]:
            headers.pop()
        selected = _indices(headers, columns)
        converted = 0
        for row in sheet.iter_rows(min_row=header_row + 1):
            for index in selected:
                if index >= len(row):
                    continue
                cell = row[index]
                if cell.value is None or cell.data_type == "f" or not isinstance(cell.value, str) or not cell.value:
                    continue
                cell.value = kruti_to_unicode(cell.value)
                converted += 1
        workbook.save(output)
        return converted
    finally:
        workbook.close()
