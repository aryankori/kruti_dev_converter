# Algorithm notes

The converter scans input from left to right and tries known source tokens in descending order of token length. This prevents a shorter token from consuming the start of a longer token: for example, vkS must be handled before v.

After token substitution, two visual-order patterns receive a second pass:

1. **Short-i matra:** the legacy key for ि is typed before the consonant sequence. The converter moves it after the consonant cluster it matches.
2. **Reph:** a trailing Z marker is moved to the beginning of the preceding matched syllable as र्.

Finally, the result is normalized to Unicode NFC. Characters without a mapping remain in the output.

## Constraints

- The mapping table is a practical initial table derived from the project's initial implementation, not an exhaustive formal specification.
- Token replacement is not reversible in general and can alter English text if it is accidentally passed as Kruti Dev input.
- Pattern-based reordering only handles cases described by the current tests. Real documents may contain unhandled clusters or font-specific behavior.
- Conversion accuracy should be evaluated with verified examples from the relevant source font and document corpus.
