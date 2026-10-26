# Supported encodings

| Encoding | Status | Notes |
|---|---|---|
| Kruti Dev 010 | Experimental / partial | Initial token mapping included; not yet exhaustively verified against authoritative reference material or every font revision. |
| DevLys | Not supported | Requires its own mapping table and test corpus. |
| Chanakya | Not supported | Requires its own mapping table and test corpus. |
| 4C Gandhi | Not supported | Requires its own mapping table and test corpus. |
| Unicode Devanagari to legacy encoding | Not supported | Reverse conversion needs separate validation and collision handling. |

Do not infer compatibility with another legacy Hindi font just because it uses similar-looking characters. Each encoding should have a separately named mapping table, tests, and documentation.
