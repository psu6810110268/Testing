import unittest
from alternating_characters import alternating_characters

class TestAlternatingCharacters(unittest.TestCase):
    def test_alternating_chars_deletions(self):
        self.assertEqual(alternating_characters("AAAA"), 3)
        self.assertEqual(alternating_characters("BBBBB"), 4)
        
    def test_alternating_chars_no_deletions(self):
        self.assertEqual(alternating_characters("ABABABAB"), 0)
        
    def test_alternating_chars_mixed(self):
        self.assertEqual(alternating_characters("AAABBB"), 4)