# Mapping validation notes

The mapping table is an initial partial implementation. The following are regression vectors, not proof of exhaustive Kruti Dev 010 coverage.

## Current regression vectors

| Legacy text | Expected Unicode | What it exercises |
|---|---|---|
| v | अ | Independent vowel |
| vk | आ | Longest-token matching |
| vkS | औ | Three-character token precedence |
| W | ॅ | Devanagari sign candra e |
| kW | ॉ | Longer open-o mapping |
| fd | कि | Pre-base short-i reordering |
| dZ | र्क | Trailing reph reordering |
| dke | काम | Matra and consonant sequence |
| Hkkjr | भारत | Common word |
| Hkkjr ,d fo'kky ns'k gS tks nf{k.k ,f'k;k esa fLFkr gSA | भारत एक विशाल देश है जो दक्षिण एशिया में स्थित है। | Longer sentence regression |

The longer sentence is also used as an external regression example by ErParmod/hindi-font-converter: https://github.com/ErParmod/hindi-font-converter/blob/598166204ba6d27e7d09cf5dfef3eba74219b098/__tests__/converter.test.js. This project uses the input/output pair as a test vector, not the other project's implementation code.

## Keys read off the font

The second half of the table in `mappings.py` (81 keys, plus half forms joined to the aa stroke) was read off the glyphs of the Kruti Dev 010 font itself, in the related project [gazette-pdf-fixer](https://github.com/aryankori/gazette-pdf-fixer). Many of these keys are rare and have only been checked against the font, not in a real document.

Curly quotes need care. Word swaps the straight quote keys for curly ones, and Kruti Dev 010 draws the other letter on them: curly double quotes are श and curly single quotes are ष. In Kruti Dev 040 Wide they draw the same letter as the straight quotes. This tool sees only text, not the font, so it always follows 010.

## Cross-check references

These public references can help spot-check tokens but do not prove that all mappings or historical variants are covered:

- Krutidevtools keyboard chart: https://krutidevtools.com/keyboard/chart/
- SahayakTools Kruti Dev keyboard reference: https://sahayaktools.in/krutidev-keyboard/
- ArarExt Unicode mapping notes: https://github.com/ararext/unicode/blob/2b8071bfa88407ab2b044cbd3d1765fa06713960/voice_krutidev/mappings.py
- SIL wsresources mapping reference: https://github.com/silnrsi/wsresources/tree/master/scripts/Deva/legacy/kruti-dev-010/mappings

The W versus kW distinction was corrected after cross-checking public mapping references.

## Next validation work

1. Obtain a non-sensitive source document whose actual font is confirmed as Kruti Dev 010.
2. Have a Hindi-literate reviewer verify expected Unicode output for short, common, and edge-case strings.
3. Add reviewed examples as synthetic fixtures, recording the source-font name and variant notes.
4. Expand coverage for conjuncts, nukta forms, special glyphs, punctuation, reph and matra ordering, and mixed Hindi-English records.
5. Keep uncertain mappings documented as unresolved rather than guessing.
