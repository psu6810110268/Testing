import unittest
from fizzbuzz import get_fizzbuzz

class TestFizzBuzz(unittest.TestCase):
    def test_fizzbuzz_divisible_by_3_and_5(self):
        self.assertEqual(get_fizzbuzz(15), "FizzBuzz")
        
    def test_fizzbuzz_divisible_by_3(self):
        self.assertEqual(get_fizzbuzz(9), "Fizz")
        
    def test_fizzbuzz_divisible_by_5(self):
        self.assertEqual(get_fizzbuzz(10), "Buzz")
        
    def test_fizzbuzz_not_divisible_by_3_or_5(self):
        self.assertEqual(get_fizzbuzz(7), "7")
        
    def test_fizzbuzz_zero(self):
        self.assertEqual(get_fizzbuzz(0), "FizzBuzz")