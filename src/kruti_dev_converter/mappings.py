"""Initial Kruti Dev 010 token table.

The table began with the mapping table supplied in the project's initial
implementation. It is intentionally documented as an initial coverage set,
not as an authoritative or exhaustive specification of every font variant.
"""

MAPPINGS: tuple[tuple[str, str], ...] = (
    # Vowels and vowel sequences
    ("vkS", "औ"), ("vks", "ओ"), ("vk", "आ"), ("v", "अ"),
    ("bZ", "ई"), ("b", "इ"), ("m", "उ"), ("Å", "ऊ"),
    (",s", "ऐ"), (",", "ए"), ("_", "ऋ"),
    # Full consonant forms and common conjuncts
    ("[k", "ख"), ("?k", "घ"), (".k", "ण"), ("/k", "ध"),
    ("Fk", "थ"), ("Hk", "भ"), ("'k", "श"), ('"k', "ष"),
    ("{k", "क्ष"), ("K", "ज्ञ"), ("J", "श्र"),
    ("d", "क"), ("x", "ग"), ("³", "ङ"), ("p", "च"),
    ("N", "छ"), ("t", "ज"), (">", "झ"), ("¥", "ञ"),
    ("V", "ट"), ("B", "ठ"), ("M", "ड"), ("<", "ढ"),
    ("r", "त"), ("n", "द"), ("u", "न"), ("i", "प"),
    ("Q", "फ"), ("c", "ब"), ("e", "म"), (";", "य"),
    ("j", "र"), ("y", "ल"), ("G", "ळ"), ("o", "व"),
    ("l", "स"), ("g", "ह"),
    # Half forms and special forms
    ("D", "क्"), ("[", "ख्"), ("X", "ग्"), ("?", "घ्"),
    ("P", "च्"), ("T", "ज्"), ("L", "स्"), ("F", "थ्"),
    ("/", "ध्"), ("U", "न्"), ("I", "प्"), ("C", "ब्"),
    ("H", "भ्"), ("E", "म्"), ("Y", "ल्"), ("O", "व्"),
    ("R", "त्"), ("Ø", "क्र"), ("W", "ॅ"), ("S", "ै"),
    # Full consonants typed as half form plus the aa stroke (k). Common in
    # hand-typed records; without these the output reads e.g. "स्ा" for "स".
    ("Dk", "क"), ("Xk", "ग"), ("Pk", "च"), ("Tk", "ज"), ("Lk", "स"),
    ("Uk", "न"), ("Ik", "प"), ("Ck", "ब"), ("Ek", "म"), ("Yk", "ल"),
    ("Ok", "व"), ("Rk", "त"),
    ("'", "श्"), ('"', "ष्"),
    # Matras, marks, punctuation, and remaining supported tokens
    ("kW", "ॉ"), (".M", "ण्ड"), ("+", "़"), ("]", ","),
    ("=", "त्र"), ("-", "."), ("ks", "ो"), ("kS", "ौ"),
    ("k", "ा"), ("h", "ी"), ("q", "ु"), ("w", "ू"),
    ("s", "े"), ("~", "्"), ("a", "ं"), ("¡", "ँ"),
    ("%", "ः"), ("z", "्र"), ("A", "।"), ("f", "ि"),
    ("Z", "Z"), ("@", "/"), ("}", "द्व"), ("`", "ृ"),
    ("¼", "("), ("½", ")"), ("&", "-"), ("¾", "3/4"),
)

# Longest tokens must be tried first (e.g. "vkS" before "v").
SORTED_MAPPINGS: tuple[tuple[str, str], ...] = tuple(
    sorted(MAPPINGS, key=lambda item: len(item[0]), reverse=True)
)
