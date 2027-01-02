"""Verify the registered exact methods against an independent BFS."""
import threading
import unittest
from core_algorithms.model import Grid, parse, DEMOS
from core_algorithms.records import solve, LIMIT
from core_algorithms.search import backtrack, bounded, exhaustive
from core_algorithms.greedy import greedy
from core_algorithms.strategies import MENU
from tests.test_model import direct, distances


class SearchTests(unittest.TestCase):
    def test_distances(self):
        """Check feasibility, replay and claimed optima on both sizes."""
        for side in (3, 4):
            g, dist = Grid(side), distances(side)
            self.assertEqual(len(dist), 512 if side == 3 else 4096)
            starts = list(range(512)) if side == 3 else [
                parse(DEMOS[key])[1] for key in ("Many solutions", "Unreachable")
            ] + [g.generate(k) for k in range(6)] + [0, g.goal]
            for s in starts:
                for method in [*MENU.values(), exhaustive]:
                    if method is greedy:
                        continue
                    r = solve(method, g, s)
                    if s not in dist:
                        self.assertEqual(r.status, "exhausted without solution")
                        self.assertFalse(r.moves)
                        continue
                    state = s
                    for i in r.moves:
                        state = direct(side, state, i)
                    self.assertEqual(state, g.goal)
                    if method is not backtrack:
                        self.assertEqual(r.status, "proven optimal")
                        self.assertEqual(len(r.moves), dist[s])
                    else:
                        self.assertEqual(r.status, "solved")

    def test_examples(self):
        """Distinguish first feasibility from minimum cost."""
        for method in MENU.values():
            self.assertEqual(solve(method, *parse(DEMOS["Centre click"])).moves, [4])
            self.assertEqual(solve(method, Grid(3), 511).moves, [])
        args = parse(DEMOS["Many solutions"])
        self.assertEqual(len(solve(backtrack, *args).moves), 8)
        self.assertEqual(solve(bounded, *args).moves, [0, 12])

    def test_tree(self):
        """Check parent transitions and every visible numerical cut."""
        g, s = parse(DEMOS["Greedy trap"])
        r, base = solve(bounded, g, s), solve(exhaustive, g, s)
        self.assertLess(r.stats["nodes"], base.stats["nodes"])
        self.assertEqual(len(base.trace), LIMIT)
        self.assertGreater(r.stats["prunes"], 0)
        seen = {}
        for e in r.trace:
            if e.parent:
                p = seen[e.parent]
                press = e.decision.startswith("press")
                self.assertEqual(e.state, g.click(p.state, p.depth) if press else p.state)
                self.assertEqual(e.cost, p.cost + press)
                self.assertEqual(e.depth, p.depth + 1)
            if e.kind == "prune":
                self.assertGreaterEqual(e.cost + e.bound, e.best)
            seen[e.node] = e
        self.assertEqual(r.path[-1].state, g.goal)

    def test_cancel(self):
        """Cancel before dispatch and during recursive search."""
        flag = threading.Event()
        flag.set()
        for method in MENU.values():
            self.assertEqual(solve(method, Grid(4), 3, flag).status, "cancelled")

        class StopSoon:
            calls = 0

            def is_set(self):
                """Trigger a deterministic cancellation after several polls."""
                self.calls += 1
                return self.calls > 12

        r = solve(exhaustive, Grid(4), 3, StopSoon())
        self.assertEqual(r.status, "cancelled")
        self.assertGreater(r.stats["nodes"], 0)
        self.assertFalse(r.moves)
