"""Greedy demonstrations and progress checks."""
import unittest
from core_algorithms.model import Grid, parse, DEMOS
from core_algorithms.greedy import greedy, gains
from core_algorithms.records import solve
from tests.test_model import direct


class GreedyTests(unittest.TestCase):
    def test_tie(self):
        """Reproduce the trap and contrast with two deliberate moves."""
        g, s = parse(DEMOS["Greedy trap"])
        scores = gains(g, s)
        self.assertGreater(scores.count(max(scores)), 1)
        r = solve(greedy, g, s)
        self.assertEqual((r.status, r.moves), ("stuck", [0]))
        self.assertEqual(g.show(g.click(s, 0)), "010/111/011")
        self.assertEqual(g.show(g.click(s, 1)), "011/001/011")
        self.assertEqual(g.click(g.click(s, 1), 3), g.goal)

    def test_progress(self):
        """Replay all 512 paths, including partial Greedy prefixes."""
        g = Grid(3)
        for state in range(512):
            r = solve(greedy, g, state)
            for i in r.moves:
                nxt = direct(3, state, i)
                self.assertGreater(nxt.bit_count(), state.bit_count())
                state = nxt
            self.assertEqual(r.status, "solved" if state == g.goal else "stuck")
            if r.status == "stuck":
                self.assertLessEqual(max(gains(g, state)), 0)
