import unittest
from caesar_cipher import caesar_cipher

class TestCaesarCipher(unittest.TestCase):
    def test_caesar_cipher_lowercase(self):
        self.assertEqual(caesar_cipher("middle-Outz", 2), "okffng-Qwvb")
        
    def test_caesar_cipher_wrap_around(self):
        self.assertEqual(caesar_cipher("xyz", 3), "abc")
        
    def test_caesar_cipher_large_k(self):
        self.assertEqual(caesar_cipher("abc", 26), "abc")
        self.assertEqual(caesar_cipher("abc", 28), "cde")