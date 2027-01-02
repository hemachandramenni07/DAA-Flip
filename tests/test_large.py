"""Independent row chasing on larger boards. Tests only."""
import unittest
from core_algorithms.model import Grid, parse, DEMOS
from core_algorithms.strategies import MENU
from core_algorithms.records import solve
from core_algorithms.greedy import greedy
from core_algorithms.search import backtrack
from tests.test_model import direct
from core_algorithms.halves import partials
from core_algorithms.records import Result


def chase(side, state):
    """Enumerate top rows. Each remaining press must fix the cell above."""
    best = None
    for top in range(1 << side):
        board, cost = state, 0
        for i in range(side*side):
            if i < side:
                press = (top >> i) & 1
            else:
                press = not (board & (1 << (i-side)))
            if press:
                board = direct(side, board, i)
                cost += 1
        if board == (1 << (side*side))-1 and (best is None or cost < best):
            best = cost
    return best


class LargeTests(unittest.TestCase):
    def test_large(self):
        """Check all strategies against row chasing and replay each path."""
        for side in (5,6):
            g = Grid(side)
            for state in [g.goal, 0, g.goal-1] + [g.generate(i) for i in range(10)]:
                self.assertEqual(parse(g.show(state))[1], state)
                optimum = chase(side, state)
                for method in MENU.values():
                    result = solve(method, g, state)
                    final = state
                    for i in result.moves:
                        final = direct(side, final, i)
                    if method is greedy:
                        self.assertEqual(result.status, "solved" if final == g.goal else "stuck")
                    elif optimum is None:
                        self.assertEqual(result.status, "exhausted without solution")
                    else:
                        self.assertEqual(final, g.goal)
                        if method is not backtrack:
                            self.assertEqual(len(result.moves), optimum)

    def test_half(self):
        """Check every enumerated left subset on the trap."""
        g, s = parse(DEMOS["Greedy trap"])
        out = Result(stats={"half nodes": 0, "half cuts": 0})
        rows = list(partials(g, range(4), range(4,9), g.goal ^ s, out))
        self.assertEqual(len(rows), 16)
        for effect, cost, bits in rows:
            state = 0
            for i in range(4):
                if bits & (1 << i):
                    state = direct(3, state, i)
            self.assertEqual((state, bits.bit_count()), (effect, cost))
