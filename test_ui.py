"""Live Tk smoke tests and round rules. Use a desktop session."""
import gc
import tkinter as tk
import time
import unittest
from main import Lab


class InterfaceTests(unittest.TestCase):
    def setUp(self):
        """Create real Tk widgets and run the event loop."""
        # Reclaim cycles from the previous test's Tcl interpreter on its owner thread.
        gc.collect()
        self.root = tk.Tk()
        self.errors = []
        self.root.report_callback_exception = lambda *args: self.errors.append(args)
        self.lab = Lab(self.root)
        self.wait()

    def wait(self):
        """Pump Tk until the worker result is accepted."""
        deadline = time.monotonic()+5
        while self.lab.job and time.monotonic() < deadline:
            self.root.update()
            time.sleep(.005)
        self.root.update()
        self.assertIsNotNone(self.lab.result)

    def tearDown(self):
        """Check callback failures as well as direct exceptions."""
        self.lab.close()
        self.root = self.lab = None
        gc.collect()
        self.assertFalse(self.errors)

    def test_explore(self):
        """Exercise preview, step, undo, redo and stale job rejection."""
        lab = self.lab
        lab.suggest()
        lab.advance()
        self.assertFalse(lab.match.human.moves)
        lab.next_move()
        self.wait()
        self.assertEqual(lab.result.status, "stuck")
        lab.history(False)
        self.wait()
        self.assertEqual(lab.result.moves, [0])
        lab.history(True)
        self.wait()
        self.assertFalse(lab.result.moves)
        lab.reset()
        old = lab.job
        lab.method.current(2)
        lab.change_method()
        self.assertTrue(old.is_set())
        self.wait()
        self.assertIn("prune", lab.tree.get("1.0","end"))
        lab.toggle("events")
        lab.toggle("events")
        self.assertEqual(lab.pos, 1)
        self.assertIsNone(lab.timer)
        lab.toggle("moves")
        lab.pause()
        self.wait()
        lab.next_move()
        self.wait()
        self.assertEqual(lab.match.human.state, lab.g.goal)

    def test_sizes(self):
        """Exercise each selector, including 6 x 6 on both player boards."""
        lab = self.lab
        for side in (3, 4, 5, 6):
            lab.size.current(side-3)
            lab.generate()
            self.wait()
            self.assertEqual(lab.g.side, side)
            for j in (3, 4):
                lab.method.current(j)
                lab.change_method()
                self.wait()
                self.assertEqual(lab.result.status, "proven optimal")
            lab.tiles[0].select(side*side-1)
            lab.tabs.select(2)
            self.root.update()
        lab.mode.current(1)
        lab.reset()
        self.wait()
        lab.play(35)
        lab.next_move()
        self.assertEqual(len(lab.match.cpu.moves), 1)

    def test_graph(self):
        """Check that each large state label fits and has two real lines."""
        lab = self.lab
        lab.size.current(3)
        lab.generate()
        lab.tabs.select(2)
        self.wait()
        canvas = lab.network
        states = [i for i in canvas.find_all() if canvas.type(i) == "text"
                  and lab.g.show(lab.start) in canvas.itemcget(i, "text")]
        self.assertEqual(len(states), 1)
        item = states[0]
        self.assertEqual(len(canvas.itemcget(item, "text").splitlines()), 2)
        x, y, right, bottom = canvas.bbox(item)
        self.assertGreater(x, 0)
        self.assertLess(right, canvas.winfo_width())
        self.assertLessEqual(bottom, canvas.winfo_height()+1)

    def test_duel(self):
        """Alternate clicks, enforce turns and finish after a stall."""
        lab = self.lab
        lab.mode.current(1)
        lab.reset()
        self.wait()
        lab.play(1)
        lab.play(3)
        self.assertEqual(lab.match.human.moves, [1])
        self.assertEqual(lab.match.cpu.state, lab.start)
        lab.next_move()
        lab.play(3)
        self.assertIn("You win", lab.match.outcome())
        lab.demo.current(1)
        lab.load_demo()
        self.wait()
        lab.play(4)
        lab.next_move()
        self.assertEqual(lab.match.outcome(), "Tie")
