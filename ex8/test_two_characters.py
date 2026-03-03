import unittest
from two_characters import alternate

class TestTwoCharacters(unittest.TestCase):
    def test_two_characters_valid(self):
        self.assertEqual(alternate("beabeefeab"), 5) # babab
        
    def test_two_characters_invalid(self):
        self.assertEqual(alternate("a"), 0)
        self.assertEqual(alternate("ab"), 2)
        
    def test_two_characters_same_consecutive(self):
        self.assertEqual(alternate("asdcbsdcagfsdbgdfanfghbsfdab"), 8)