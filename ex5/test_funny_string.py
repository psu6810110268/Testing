import unittest
from funny_string import funny_string

class TestFunnyString(unittest.TestCase):
    def test_funny_string_is_funny(self):
        self.assertEqual(funny_string("acxz"), "Funny")
        
    def test_funny_string_is_not_funny(self):
        self.assertEqual(funny_string("bcxz"), "Not Funny")
        
    def test_funny_string_same_chars(self):
        self.assertEqual(funny_string("aaaa"), "Funny")