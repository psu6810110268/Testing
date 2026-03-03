import unittest
from number_utils import is_prime_list

class TestNumberUtils(unittest.TestCase):
    def test_prime_numbers(self):
        self.assertEqual(is_prime_list([2, 3, 5]), [True, True, True])
        
    def test_non_prime_numbers(self):
        self.assertEqual(is_prime_list([4, 6, 8]), [False, False, False])
        
    def test_mixed_numbers(self):
        self.assertEqual(is_prime_list([1, 2, 4]), [False, True, False])
        
    def test_negative_and_zero(self):
        self.assertEqual(is_prime_list([-1, 0, 1]), [False, False, False])
        
    def test_empty_list(self):
        self.assertEqual(is_prime_list([]), [])