"""Ordering and cheapest-match tests independent of the board."""
import unittest
from core_algorithms.sorting import merge_sort, cheapest


class SortingTests(unittest.TestCase):
    def test_duplicates(self):
        """Check a duplicate effect whose first input row costs too much."""
        data = [(3,4,15), (2,1,2), (3,1,4), (0,0,0), (3,1,1)]
        rows = merge_sort(data)
        self.assertEqual(rows, sorted(data, key=lambda row: row[:2]))
        self.assertEqual(cheapest(rows, 3), (3,1,4))
        for target in (-1,1,4):
            self.assertIsNone(cheapest(rows, target))
        self.assertIsNone(cheapest([], 0))
