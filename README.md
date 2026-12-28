# Flip Lab

**Design and Analysis of Algorithms · B.Tech CSE · Amrita Vishwa Vidyapeetham, Coimbatore**

Can the move that lights the most squares leave you stuck? Flip Lab lets you play a grid puzzle against five CPU strategies, inspect each decision and compare the number of clicks needed to solve the same board.

> **Project status**  
> The team is adding the source files in stages. The run instructions below require the complete project. The examples and test results come from the integrated local build.

[Team contributions](#team-contributions) · [How to play](#how-to-play) · [Run on Windows](#run-on-windows) · [Algorithms](#algorithms) · [Tests](#tests)

## Team contributions

The table lists each member's **assigned responsibilities**. The [commit history](https://github.com/hemachandramenni07/DAA-Flip/commits/main/) records the changes submitted to GitHub.

| Team member | Responsibility | Implementation | Tests and documentation |
| --- | --- | --- | --- |
| **Sri Varshini S** | Build the grid and its neighbour graph, generate solvable boards, manage move history and enumerate each half of the search. | `model.py`, `halves.py` | `test_model.py`, `test_large.py`, `MILESTONES.md` |
| **M.Yasaswini** | Score greedy moves, resolve ties, implement merge sort and find the cheapest matching effect with binary search. | `greedy.py`, `sorting.py` | `test_greedy.py`, `test_sorting.py`, `README.md` maintenance |
| **M.Hemachandra** | Define solver results and traces, implement backtracking and branch and bound, combine the two search halves and compare solver performance. | `records.py`, `search.py`, `combine.py`, `measure.py` | `test_exact.py`, `measurements.json`, `CONTRIBUTING.md`, `VERIFICATION.md` |
| **P.Oviyaa** | Build the Tkinter interface, manage turns, display graphs and search playback, integrate the solvers and implement dynamic programming. | `main.py`, `match.py`, `visuals.py`, `strategies.py`, `dynamic.py`, `Start Flip Lab.bat` | `test_dynamic.py`, `test_ui.py`, `make_guide.py`, `Flip_Review_1_Team_Guide.pdf` |

## How to play

Light every square in as few clicks as possible. **Gold** means light and **navy** means dark. Clicking a square flips it and its immediate neighbours above, below, left and right. Diagonals stay unchanged.

- **Preview a move.** The small diagram on each tile shows which squares flip together. Hover to see the mint outline, or focus the board and use the arrow keys. Press Enter or Space to play.
- **Explore.** Try your own moves, undo or redo a click, or request a hint. **Move +1** applies a solver move. **Event +1** previews a search decision without changing your score.
- **Human vs CPU.** Start on identical, separate boards. You move first. Select **CPU step** after your turn or enable **Play** for automatic replies. The lower completed move count wins. Equal counts tie. If the CPU stalls, finish your board to win.
- **Choose a puzzle.** Use **Type** for a named example or a random board from 3×3 to 6×6. Share the size and seed to replay a generated puzzle with **Load seed**. **Edit board** accepts rows such as `101/000/101`, where 1 means light.
- **Inspect the solver.** **Analysis** shows the plan and its cost. **Search tree** shows decisions and pruned branches. **Graphs** shows cell connections and the board change caused by a click.

### Try the Greedy trap

Open **Explore → Greedy trap**, select **R1 Greedy** and press **Move +1**. Cell 1 raises the light count from five to six. Greedy then stalls because no single click improves that count.

Press **Reset**, then click **2** and **4**. The first move keeps the light count at five but puts all four remaining dark squares within reach of the second move.

```text
Cell numbers     Start          Click 2        Click 4
  1 2 3          1 0 0          0 1 1          1 1 1
  4 5 6          0 1 1    →     0 0 1    →     1 1 1
  7 8 9          0 1 1          0 1 1          1 1 1
```

## Run on Windows

Use Python 3.11 or newer with Tcl/Tk. The game uses the Python standard library and runs offline. Open a terminal in the folder containing `main.py`.

```powershell
py -m tkinter
```

Close the Tk test window, then launch the game.

```powershell
py main.py
```

You can also double-click **Start Flip Lab.bat**. If Windows cannot find `py`, try `python`. If the Tk check fails, enable Tcl/Tk in the Python installer. The optional PDF generator requires ReportLab.

## Algorithms

The **cell graph** connects squares that share an edge. The **state graph** has a vertex for each board configuration. Each click follows one reversible edge with cost one.

For a board of `N` squares, the game stores the state as an integer. Each square has a mask containing itself and its neighbours. A move computes `next = state XOR mask[cell]`. Clicking twice cancels the change, and the order of clicks does not affect the final board. A shortest solution therefore needs each square at most once.

| Review | CPU strategy | Decision rule | Guarantee |
| --- | --- | --- | --- |
| 1 | Greedy | Choose the largest positive gain in lit squares. Break ties by lowest cell number. | Can stall on a solvable board. |
| 1 and 3 | Backtracking | Explore skip and press branches. Reject a branch if a dark square can no longer change. | Finds the first solution or proves none exists. |
| 1 | Branch and Bound | Prune when clicks used plus `ceil(dark / 5)` cannot beat the best solution found. | Finds a minimum or proves impossibility. |
| 2 | Divide and Conquer | Split the choices, merge-sort one half by effect and cost, then binary-search for complementary effects. | Finds a minimum or proves impossibility. |
| 3 | Dynamic Programming | Keep the cheapest way to produce each flip effect using two rolling tables. | Finds a minimum or proves impossibility. |

### Cost comparison

For the supported boards, masks fit in 36 bits. The bounds below exclude the displayed trace. Let `B = 2^ceil(N/2)` and let `Rᵢ` count distinct effects retained after processing `i` squares.

| Method | Time | Auxiliary space |
| --- | --- | --- |
| Greedy | O(N²) | O(N) |
| Backtracking and Branch and Bound | O(2<sup>N</sup> + N²) worst case | O(N) |
| Divide and Conquer | O(N × B) | O(B + N) |
| Dynamic Programming | O(N + Σ Rᵢ) expected with dictionary lookups | O(N + max Rᵢ) |

## Tests

Run the suite from the complete project folder. The interface tests briefly open real Tk windows.

```powershell
py -m unittest -v
```

The integrated Windows build passed **18 tests** on Python 3.12 and 3.15. Checks include all 512 starting states on 3×3, selected larger boards, move replay, turn order and the random size controls.

| Example | Result to check |
| --- | --- |
| Centre click | Clicking cell 5 solves the board in one move. |
| Many solutions | Backtracking finds an eight-click route. Branch and Bound proves that two clicks, 1 and 13, suffice. |
| Unreachable | The exact solvers establish that no solution exists. |
| 6×6 with seed 42 | Greedy stalls after four moves. All three minimum-cost solvers return 18 moves. |

Run `py measure.py` to regenerate `measurements.json` with five-run medians. Timings depend on the machine. Compare move counts and search statistics on the same board.

## Reference

The puzzle uses the cross-shaped move from [Simon Tatham's Flip](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/flip.html). Flip Lab adds a two-player race, five CPU strategies and interactive views of the algorithms.
