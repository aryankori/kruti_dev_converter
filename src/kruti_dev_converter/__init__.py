"""Offline Kruti Dev 010 to Unicode Devanagari conversion."""

from .converter import kruti_to_unicode
from .detection import looks_like_kruti

__all__ = ["kruti_to_unicode", "looks_like_kruti"]
__version__ = "0.1.0"
