import unittest
from analyzer import analyze_password

class TestPasswordAnalyzer(unittest.TestCase):

    def test_strong_password(self):
        score = analyze_password("AVeryLongPassword12345!")
        self.assertGreater(score, 0)

    def test_common_password(self):
        score = analyze_password("password123")
        self.assertLess(score, 50)

    def test_short_password(self):
        score = analyze_password("abc")
        self.assertLess(score, 50)

if __name__ == "__main__":
    unittest.main()