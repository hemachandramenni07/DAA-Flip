"""Regression tests for the four arcade modes and teaching views."""
import unittest
from gameplay.controller import Game, METHODS
from core_algorithms.model import Grid


class GameTests(unittest.TestCase):
    def setUp(self):
        self.g = Game()

    def act(self, op, **kwargs):
        return self.g.act({"op": op, **kwargs})

    def test_watch(self):
        self.act("mode", watch=True)
        for size in range(3, 7):
            self.act("start", name="Generated", size=size, seed=42)
            v = self.act("method", id=4)
            self.assertTrue(v["watch"])
            start = v["human"]["state"]
            self.assertEqual(self.act("move", cell=0)["human"]["state"], start)
            moves = list(v["plan"]["moves"])
            for i in moves:
                v = self.act("step")
                self.assertEqual(v["human"]["moves"][-1], i)
            self.assertEqual(v["human"]["state"], Grid(size).goal)
            self.act("undo")
            self.assertEqual(self.act("redo")["human"]["state"], Grid(size).goal)

    def test_duel(self):
        self.act("start", name="Greedy trap")
        self.act("mode", duel=True)
        self.assertTrue(self.act("move", cell=1)["cpuTurn"])
        self.assertEqual(self.act("move", cell=3)["human"]["moves"], [1])
        self.act("step")
        self.assertIn("You win",self.act("move", cell=3)["outcome"])

    def test_compare(self):
        v = self.act("move", cell=1)
        for name, costs in (("Greedy trap",[1,2,2,2,2]),("Many solutions",[2,8,2,2,2])):
            c = self.act("compare", name=name)
            self.assertEqual([len(run["moves"]) for run in c["runs"]], costs)
            self.assertEqual(self.act("state"), v)

    def test_solo(self):
        self.act("start",name="Custom",rows="100/011/011")
        self.assertEqual(self.act("step")["plan"]["status"], "stuck")
        self.act("undo")
        self.act("method",id=2)
        self.assertEqual(self.act("step")["human"]["moves"],[1])
        self.assertEqual(self.act("step")["human"]["state"],511)
        self.assertEqual(self.act("undo")["human"]["moves"],[1])

    def test_impossible(self):
        self.act("mode",watch=True)
        self.act("start",name="Unreachable")
        for i in range(len(METHODS)):
            v = self.act("method",id=i)
            self.assertEqual(v["plan"]["status"], "exhausted without solution" if i else "stuck")

    def test_high_bit(self):
        v = self.act("start", name="Generated", size=6, seed=99)
        self.assertEqual(self.act("move",cell=35)["human"]["state"],v["initial"] ^ v["masks"][35])
        self.assertEqual(self.act("undo")["human"]["state"],v["initial"])


    def test_forecast_trap(self):
        state = self.act("state")["practice"]
        result = self.act("forecast", size=3, state=state, cell=2)
        self.assertEqual(result["distance"], 2)
        mine, greedy, dp = result["branches"]
        self.assertEqual([b["gain"] for b in (mine, greedy, dp)], [1, 1, 0])
        self.assertEqual([b["left"] for b in (mine, greedy, dp)], [3, 3, 1])
        self.assertEqual([b["extra"] for b in (mine, greedy, dp)], [2, 2, 0])
        self.assertEqual([b["outcome"] for b in (mine, greedy, dp)],
                         ["longer", "stalled", "optimal"])
        self.assertEqual(greedy["moves"], [0])
        self.assertEqual(dp["moves"], [1, 3])
        stalled = self.act("forecast", size=3, state=greedy["boards"][-1], cell=0)
        no_press = stalled["branches"][1]
        self.assertEqual(no_press["moves"], [])
        self.assertIsNone(no_press["extra"])
        self.assertIsNone(no_press["gain"])

    def test_forecast_tie(self):
        v = self.act("start", name="Many solutions")
        for pick in (0, 12):
            mine = self.act("forecast", size=4, state=v["initial"], cell=pick)["branches"][0]
            self.assertEqual(mine["outcome"], "optimal")
            self.assertEqual(mine["extra"], 0)
            self.assertEqual(mine["left"], 1)

    def test_forecast_replay(self):
        for size in range(3, 7):
            grid = Grid(size)
            state = grid.generate(42)
            r = self.act("forecast", size=size, state=state, cell=grid.n-1)
            self.assertEqual(r["branches"][0]["moves"][0], grid.n-1)
            for b in r["branches"]:
                board = state
                self.assertEqual(b["boards"][0], board)
                for k, move in enumerate(b["moves"]):
                    board = grid.click(board, move)
                    self.assertEqual(b["boards"][k+1], board)
                self.assertEqual(board == grid.goal, b["outcome"] != "stalled")
                if b["moves"]:
                    self.assertEqual(b["extra"], 1+b["left"]-r["distance"])

    def test_forecast_isolated(self):
        import copy
        for mode in ({}, {"watch": True}, {"duel": True}):
            self.act("mode", **mode)
            self.act("step")
            if not mode:
                self.act("undo")
            before = copy.deepcopy(self.act("state"))
            self.act("forecast", size=3, state=before["practice"], cell=1)
            self.assertEqual(self.act("state"), before)

    def test_forecast_unavailable(self):
        for name, status in (("Unreachable", "unreachable"), ("All light", "solved")):
            v = self.act("start", name=name)
            self.assertEqual(self.act("forecast", size=v["size"], state=v["initial"], cell=0),
                             {"status": status})
        for size, state, cell in ((2, 0, 0), (7, 1, 1), (3, -1, 0), (3, 512, 0),
                                  (3, 0, -1), (6, 0, 36), (4, 0, True)):
            with self.assertRaises(ValueError):
                self.act("forecast", size=size, state=state, cell=cell)
