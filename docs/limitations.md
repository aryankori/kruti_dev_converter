# Known limitations

- The converter does not automatically confirm the input encoding.
- Detection is heuristic and can produce false positives or negatives.
- Kruti Dev mapping coverage is partial and needs verified examples for uncommon conjuncts, nukta forms, punctuation, and custom font variants.
- Curly quotes are read as in Kruti Dev 010. Text set in Kruti Dev 040 comes out with श and ष swapped where the source has curly quotes.
- `$`, `(`, `)`, `*`, `:`, `#` and similar keys draw other characters in this font, so English text mixed into a converted cell changes.
- Text embedded inside images is not converted; OCR is out of scope.
- DOCX conversion with formatting preservation is not implemented.
- CSV output is re-serialized, so quoting and line endings can change.
- XLSX conversion handles selected string cells only. openpyxl may not preserve every advanced Excel feature, macro, extension, or external connection.
- Linguistic accuracy is not validated automatically.

Preserve the original for official or high-value records. Have an appropriate reviewer compare converted output, with particular attention to names, dates, quantities, and financial values.
