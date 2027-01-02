"""Board invariants and an independent, test-only distance oracle."""
from collections import deque
import unittest
from core_algorithms.model import Grid, Board, parse, DEMOS


def direct(side, state, i):
    """Toggle a flat array by Manhattan distance, without using Grid."""
    row, col = divmod(i, side)
    bits = [(state >> k) & 1 for k in range(side*side)]
    for k in range(len(bits)):
        if abs(row-k//side) + abs(col-k%side) <= 1:
            bits[k] = 1 - bits[k]
    return sum(b << k for k, b in enumerate(bits))


def distances(side):
    """Visit each state once in increasing distance from all light."""
    goal = 2**(side*side)-1
    queue, dist = deque([goal]), {goal: 0}
    while queue:
        s = queue.popleft()
        for i in range(side*side):
            child = direct(side, s, i)
            if child not in dist:
                dist[child] = dist[s]+1
                queue.append(child)
    return dist


class ModelTests(unittest.TestCase):
    def test_masks(self):
        """Check all corners, edges, interiors and reversible pairs."""
        for side in (3, 4):
            g = Grid(side)
            for i, mask in enumerate(g.masks):
                self.assertEqual(mask, direct(side, 0, i))
                self.assertEqual(g.click(g.click(11, i), i), 11)
                for j in range(g.n):
                    self.assertEqual(g.click(g.click(5, i), j), g.click(g.click(5, j), i))

    def test_editor(self):
        """Round-trip every fixture and reject invalid rows."""
        for text in DEMOS.values():
            g, s = parse(text)
            self.assertEqual(g.show(s), text)
        for bad in ("", "000/000/00x", "11/11", "000/000/0"):
            self.assertRaises(ValueError, parse, bad)

    def test_seed(self):
        """Verify determinism, solvability and nontriviality."""
        for side in (3, 4):
            g, dist = Grid(side), distances(side)
            for seed in range(100):
                state = g.generate(seed)
                self.assertEqual(state, g.generate(seed))
                self.assertGreater(dist[state], 0)

    def test_history(self):
        """Check independent stacks and redo invalidation."""
        g, s = parse(DEMOS["Centre click"])
        a, b = Board(g, s), Board(g, s)
        a.play(4)
        self.assertEqual((a.state, b.state), (g.goal, s))
        a.history()
        self.assertEqual(a.state, s)
        a.history(True)
        self.assertEqual(a.state, g.goal)
        a.history()
        a.play(2)
        self.assertIsNone(a.history(True))
        self.assertFalse(b.moves)
