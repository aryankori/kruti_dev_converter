"""Kruti Dev 010 text conversion to Unicode Devanagari."""
from __future__ import annotations

import re
import unicodedata

from .mappings import SORTED_MAPPINGS

_CONSONANT = r"[\u0915-\u0939\u0958-\u095f\u0978-\u097f]"
_SHORT_I = re.compile(rf"ि((?:{_CONSONANT}्)*{_CONSONANT})")
_REPH = re.compile(rf"((?:{_CONSONANT}्)*{_CONSONANT}[ा-ौिंँ]*)Z")
_NUMERIC_ONLY = re.compile(r"[\d\s.,:/+\-]+")


def _substitute_tokens(text: str) -> str:
    """Substitute known legacy tokens, trying longer tokens first."""
    output: list[str] = []
    position = 0
    while position < len(text):
        for source, target in SORTED_MAPPINGS:
            if text.startswith(source, position):
                output.append(target)
                position += len(source)
                break
        else:
            output.append(text[position])
            position += 1
    return "".join(output)


def kruti_to_unicode(text: str) -> str:
    """Convert an explicitly identified Kruti Dev 010 string to Unicode.

    This function does not auto-detect the input encoding. Ordinary Latin text
    can contain the same characters as Kruti Dev's legacy key mapping, so pass
    only text that you know is encoded in Kruti Dev 010.
    """
    if not text or _NUMERIC_ONLY.fullmatch(text):
        return text
    converted = _substitute_tokens(text)
    converted = _SHORT_I.sub(lambda match: match.group(1) + "ि", converted)
    converted = _REPH.sub(lambda match: "र्" + match.group(1), converted)
    converted = converted.replace("Z", "र्")
    return unicodedata.normalize("NFC", converted)
