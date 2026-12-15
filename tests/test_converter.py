import unittest

from kruti_dev_converter import kruti_to_unicode, looks_like_kruti


class ConversionTests(unittest.TestCase):
    def test_single_tokens_and_longest_match(self):
        self.assertEqual(kruti_to_unicode("v"), "अ")
        self.assertEqual(kruti_to_unicode("vk"), "आ")
        self.assertEqual(kruti_to_unicode("vkS"), "औ")
        self.assertEqual(kruti_to_unicode("W"), "ॅ")
        self.assertEqual(kruti_to_unicode("kW"), "ॉ")
        self.assertEqual(kruti_to_unicode("[k"), "ख")
        self.assertEqual(kruti_to_unicode("Hk"), "भ")

    def test_common_words_from_mapping_table(self):
        self.assertEqual(kruti_to_unicode("dke"), "काम")
        self.assertEqual(kruti_to_unicode("Hkkjr"), "भारत")
        self.assertEqual(kruti_to_unicode("lkekU;"), "सामान्य")
        self.assertEqual(kruti_to_unicode("jktk"), "राजा")

    def test_long_regression_sentence(self):
        encoded = "Hkkjr ,d fo'kky ns'k gS tks nf{k.k ,f'k;k esa fLFkr gSA"
        expected = "भारत एक विशाल देश है जो दक्षिण एशिया में स्थित है।"
        self.assertEqual(kruti_to_unicode(encoded), expected)

    def test_short_i_matras_are_reordered(self):
        self.assertEqual(kruti_to_unicode("fd"), "कि")
        self.assertEqual(kruti_to_unicode("fFk"), "थि")

    def test_reph_is_reordered(self):
        self.assertEqual(kruti_to_unicode("dZ"), "र्क")

    def test_numeric_strings_are_preserved(self):
        for value in ("", "123", "12,345.67", "2026-10-26", "  /  "):
            self.assertEqual(kruti_to_unicode(value), value)

    def test_unknown_characters_are_preserved(self):
        self.assertEqual(kruti_to_unicode("[k🙂"), "ख🙂")

    def test_output_is_unicode_devanagari(self):
        self.assertEqual(kruti_to_unicode("Hkkjr"), "भारत")

    def test_half_form_plus_aa_stroke_is_a_full_consonant(self):
        # Synthetic, non-sensitive vectors.
        self.assertEqual(kruti_to_unicode("Lkkou"), "सावन")
        self.assertEqual(kruti_to_unicode("Ekkuo"), "मानव")
        self.assertEqual(kruti_to_unicode("Ikkuh"), "पानी")
        self.assertEqual(kruti_to_unicode("cYYkk"), "बल्ला")
        self.assertEqual(kruti_to_unicode("Rkkjk"), "तारा")

    def test_detection_is_only_a_heuristic(self):
        self.assertTrue(looks_like_kruti("lkekU;"))
        self.assertFalse(looks_like_kruti("सामान्य"))
        self.assertFalse(looks_like_kruti("12345"))
        self.assertFalse(looks_like_kruti("ordinary English"))


if __name__ == "__main__":
    unittest.main()
