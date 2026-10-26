import csv
import tempfile
import unittest
from pathlib import Path

from kruti_dev_converter.spreadsheets import convert_csv, convert_xlsx

try:
    import openpyxl
except ImportError:
    openpyxl = None


class CsvConversionTests(unittest.TestCase):
    def test_selected_column_only_and_source_preserved(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "source.csv"
            output = Path(directory) / "converted.csv"
            with source.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.writer(handle)
                writer.writerow(["legacy_name", "amount", "english_note"])
                writer.writerow(["Hkkjr", "12,345", "ordinary English"])
                writer.writerow(["", "42", "unchanged"])
            original = source.read_bytes()

            count = convert_csv(source, output, columns=["legacy_name"])
            self.assertEqual(count, 2)
            with output.open("r", encoding="utf-8", newline="") as handle:
                rows = list(csv.reader(handle))
            self.assertEqual(rows[1], ["भारत", "12,345", "ordinary English"])
            self.assertEqual(rows[2], ["", "42", "unchanged"])
            self.assertEqual(source.read_bytes(), original)

    def test_missing_column_and_in_place_conversion_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "source.csv"
            output = Path(directory) / "converted.csv"
            source.write_text("name,amount\nHkkjr,123\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "not found"):
                convert_csv(source, output, columns=["missing"])
            self.assertTrue(source.exists())
            self.assertFalse(output.exists())
            with self.assertRaisesRegex(ValueError, "must differ"):
                convert_csv(source, source, columns=["name"])
            self.assertIn("Hkkjr", source.read_text(encoding="utf-8"))

    def test_existing_output_requires_explicit_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "source.csv"
            output = Path(directory) / "converted.csv"
            source.write_text("name\nHkkjr\n", encoding="utf-8")
            output.write_text("keep me\n", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                convert_csv(source, output, columns=["name"])
            self.assertEqual(output.read_text(encoding="utf-8"), "keep me\n")


@unittest.skipIf(openpyxl is None, "openpyxl is an optional dependency")
class XlsxConversionTests(unittest.TestCase):
    def test_selected_strings_converted_but_formulas_and_numbers_are_preserved(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "source.xlsx"
            output = Path(directory) / "converted.xlsx"
            book = openpyxl.Workbook()
            sheet = book.active
            sheet.title = "Records"
            sheet.append(["legacy_name", "count", "note"])
            sheet.append(["Hkkjr", 123, "ordinary note"])
            sheet.append(["=1+1", 456, "untouched"])
            sheet["A2"].font = openpyxl.styles.Font(bold=True)
            book.save(source)
            book.close()

            count = convert_xlsx(source, output, sheet_name="Records", columns=["legacy_name"])
            self.assertEqual(count, 1)
            result = openpyxl.load_workbook(output, data_only=False)
            try:
                sheet = result["Records"]
                self.assertEqual(sheet["A2"].value, "भारत")
                self.assertEqual(sheet["B2"].value, 123)
                self.assertEqual(sheet["C2"].value, "ordinary note")
                self.assertEqual(sheet["A3"].value, "=1+1")
                self.assertEqual(sheet["B3"].value, 456)
                self.assertTrue(sheet["A2"].font.bold)
            finally:
                result.close()

    def test_missing_sheet_or_column_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "source.xlsx"
            output = Path(directory) / "converted.xlsx"
            book = openpyxl.Workbook()
            book.active.append(["name"])
            book.save(source)
            book.close()
            with self.assertRaisesRegex(ValueError, "worksheet not found"):
                convert_xlsx(source, output, sheet_name="Missing", columns=["name"])
            with self.assertRaisesRegex(ValueError, "not found"):
                convert_xlsx(source, output, sheet_name="Sheet", columns=["missing"])


if __name__ == "__main__":
    unittest.main()
