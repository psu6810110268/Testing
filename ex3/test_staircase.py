import unittest
from staircase import create_staircase

class TestStaircase(unittest.TestCase):
    def test_give_2_with_hash_should_be_hh(self):
        # Arrange (เตรียมข้อมูล) [cite: 88-90]
        n = 2
        pattern = '#'
        expected_output = " #\n##"
        
        # Act (กระทำ/เรียกใช้งาน) [cite: 91-93]
        result = create_staircase(n, pattern)
        
        # Assert (ตรวจสอบผลลัพธ์) [cite: 94-98]
        self.assertEqual(result, expected_output)

    def test_give_4_with_hash(self):
        self.assertEqual(create_staircase(4), "   #\n  ##\n ###\n####")
        
    def test_give_1_with_star(self):
        self.assertEqual(create_staircase(1, '*'), "*")
        
    def test_give_0_should_be_empty(self):
        self.assertEqual(create_staircase(0), "")
        
    def test_give_negative_number(self):
        self.assertEqual(create_staircase(-5), "")