import unittest
import sys

sys.path.append("../")
from c11_binary_search import binary_search
# from c11_binary_search import binary_search


class TestBinarySearch(unittest.TestCase):
    def test_1(self):
        sequence_a = [2, 7, 12, 17, 34, 75, 97]
        res = binary_search(sequence_a, 12)
        self.assertEqual(res, 2)

    def test_2(self):
        sequence_a = [2, 7, 12, 17, 34, 75, 97]
        res = binary_search(sequence_a, 19)
        self.assertEqual(res, None)

    def test_3(self):
        sequence_a = []
        res = binary_search(sequence_a, 19)
        self.assertEqual(res, None)

    def test_4(self):
        sequence_a = [2, 2, 2, 2, 2, 2]
        res = binary_search(sequence_a, 2)
        self.assertEqual(res, 2)

    def test_5(self):
        sequence_a = [2]
        res = binary_search(sequence_a, 2)
        self.assertEqual(res, 0)

    def test_6(self):
        sequence_a = [2]
        res = binary_search(sequence_a, 3)
        self.assertEqual(res, None)


if __name__ == "__main__":
    unittest.main()
