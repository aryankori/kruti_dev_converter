"""Kruti Dev 010 text conversion to Unicode Devanagari."""
from __future__ import annotations

import re
import unicodedata

from .mappings import SORTED_MAPPINGS

_CONSONANT = r"[\u0915-\u0939\u0958-\u095f\u0978-\u097f]"
_SHORT_I = re.compile(rf"ि((?:{_CONSONANT}्)*{_CONSONANT})")
_REPH = re.compile(rf"((?:{_CONSONANT}्)*{_CONSONANT}[ा-ौिंँ]*)Z")
_NUMERIC_ONLY = re.compile(r"[\d\s.,:/+\-]+")


_TARGETS = dict(reversed(SORTED_MAPPINGS))  # for a key listed twice, the first wins
# Tokens of two or more keys, longest first, so that "vkS" is found before "vk".
_LONG_TOKEN = re.compile("(" + "|".join(re.escape(source) for source, _ in SORTED_MAPPINGS if len(source) > 1) + ")")
_SINGLE_KEYS = str.maketrans({source: target for source, target in _TARGETS.items() if len(source) == 1})


def _substitute_tokens(text: str) -> str:
    """Substitute known legacy tokens, trying longer tokens first."""
    # The split puts long tokens at the odd places and the text between them,
    # where only single keys are left to replace, at the even places.
    parts = _LONG_TOKEN.split(text)
    parts[::2] = [part.translate(_SINGLE_KEYS) for part in parts[::2]]
    parts[1::2] = [_TARGETS[part] for part in parts[1::2]]
    return "".join(parts)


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
