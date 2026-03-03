import unittest
from grid_challenge import grid_challenge

class TestGridChallenge(unittest.TestCase):
    def test_grid_challenge_yes(self):
        grid = ['ebacd', 'fghij', 'olmkn', 'trpqs', 'xywuv']
        self.assertEqual(grid_challenge(grid), "YES")
        
    def test_grid_challenge_no(self):
        grid = ['mpxz', 'abcd', 'wlmf']
        self.assertEqual(grid_challenge(grid), "NO")
        
    def test_grid_challenge_single_element(self):
        self.assertEqual(grid_challenge(['a']), "YES")