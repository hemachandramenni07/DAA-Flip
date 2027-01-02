"""DP layer checks, including the large-board reduction."""
import unittest
from core_algorithms.model import Grid
from core_algorithms.records import solve
from core_algorithms.dynamic import dynamic


class DynamicTests(unittest.TestCase):
    def test_layers(self):
        """Validate exact table sizes on 3 x 3 and discarded states on 6 x 6."""
        r = solve(dynamic, Grid(3), 0)
        self.assertEqual([e.depth for e in r.trace], list(range(1,10)))
        self.assertEqual((r.stats["entries"], r.stats["peak"]), (1023,512))
        g = Grid(6)
        r = solve(dynamic, g, g.generate(42))
        self.assertGreater(r.stats["discarded"], 0)
        self.assertEqual(len(r.moves), 18)
