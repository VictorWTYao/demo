import unittest
from src.ai import greet, add

class TestAI(unittest.TestCase):

    def test_greet(self):
        self.assertEqual(greet("Developer"), "Hello, Developer! This is your demo AI script.")

    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(-1, -1), -2)

if __name__ == "__main__":
    unittest.main()