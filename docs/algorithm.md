# Algorithm notes

The converter scans input left to right and tries known source tokens in descending token length. This prevents shorter tokens consuming the beginning of longer ones.

After token substitution, two visual-order patterns receive a second pass:

1. **Short-i matra:** the legacy key for ि is typed before the consonant sequence. The converter moves it after the matched consonant cluster.
2. **Reph:** a trailing Z marker is moved to the beginning of the preceding matched syllable as र्.

The result is normalized to Unicode NFC. Characters without a mapping remain in the output.

## Important constraints

- The table is a practical initial mapping, not an exhaustive formal specification.
- Token replacement is not reversible in general and can alter English text if given the wrong input encoding.
- Reordering is pattern-based and may not cover all clusters or historical font variants.
- W maps to ॅ, while the longer token kW maps to ॉ in the current mapping convention. Regression tests cover this distinction.
- CSV output is re-serialized; XLSX conversion uses openpyxl and does not guarantee preservation of every advanced workbook feature.

Accuracy must be evaluated against verified examples from the actual source font and document corpus.
