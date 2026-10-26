"""Best-effort detection helpers; these are not encoding validators."""
from __future__ import annotations

import re

_DEVANAGARI = re.compile(r"[\u0900-\u097f]")
_LEGACY_SIGNALS = re.compile(r"[\[\];'/~<>?{}¡³Ø¼½¾]|[a-z][A-Z]")


def looks_like_kruti(text: str) -> bool:
    """Return a heuristic guess for legacy Kruti-like text.

    This is a hint, not a reliable classifier. Kruti Dev uses ordinary Latin
    characters for many glyphs, so some inputs cannot be distinguished from
    English based on text alone. The converter deliberately does not call this
    function implicitly; applications should let users confirm the encoding.
    """
    if not text or _DEVANAGARI.search(text):
        return False
    if not any(char.isalpha() for char in text):
        return False
    return bool(_LEGACY_SIGNALS.search(text))
