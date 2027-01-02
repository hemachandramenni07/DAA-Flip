# Flip Lab
**DAA case study • Amrita Vishwa Vidyapeetham, Coimbatore • B.Tech CSE**

Can a move that lights more cells get you stuck? Open the default puzzle, choose **Move +1** and read the next gain table. Then **Reset** and click **2**, **4**. The exact solvers explain why those two moves suffice.

## Run offline on Windows 11

1. Extract the complete ZIP. Open the DAA-Flip folder containing main.py. Use Windows Python 3.11 or newer with Tcl/Tk installed.
2. Run `py -m tkinter` to check the GUI, then close its test window.
3. Double-click **Start Flip Lab.bat** or run `py main.py` (also `python main.py`). No pip install, server, network, sign-in or data store is needed to play.
4. Run `py -m unittest -v` from the same directory. The UI tests briefly open real windows. Leave those test windows alone. See VERIFICATION.md for coverage.

| Proposed reviewer | Roll number | Scope |
|---|---|---|
| Sri Varshini S | CB.SC.U4CSE25057 | Grid, masks, history, generation, half enumeration |
| M.Yasaswini | CB.SC.U4CSE25031 | Greedy, tie rules, merge sort, ordering tests |
| M.Hemachandra | CB.SC.U4CSE25032 | Exact tree search, combination, comparison |
| P.Oviyaa | CB.SC.U4CSE25043 | Tkinter, controller, trace, graph, DP |

This is a generated project for team review. Ownership is proposed. See CONTRIBUTING.md for genuine follow-up work and MILESTONES.md for the two separate assessment schemes.

## How to play

Light every cell. Each click changes the chosen cell and all existing neighbours directly above, below, left and right. Diagonals stay unchanged. Gold means light (1), navy means dark (0). Hover or use the arrow keys to preview the mint outline. Press Enter or Space on the focused board. Cell numbers run from 1 across the top row and continue left to right.

- **Explore** allows arbitrary moves. Undo removes a counted move, redo restores it and a new branch clears redo. Hint, Event +1 and Play trace cost zero. Move +1 and Play execute real clicks. An edit or real click triggers a fresh plan, so the remaining route can change. Pause and resume with the same playback control. Speed applies to either timer. Cancel ends pending work or playback. Reset solves again from the original board and zeros scores.
- **Human vs CPU** is our classroom variation. You go first each round on independent copies. Choose CPU step after your click or enable Play for automatic replies. When one player finishes the other may keep going. A stalled CPU forfeits once you finish. Compare completed move counts, with equal counts a tie. No hint or history buttons in matches. The plan stays visible for instruction. Reset, switching mode or changing the match solver restarts scores. In Explore a solver change preserves your position.
- **Board controls** offer five named examples, square sizes 3 through 6, a reproducible integer seed and a row editor. New puzzle increments the seed. Load seed recreates it. Generation applies N legal random clicks from the goal and one extra if still solved. Only the resulting state goes to search. Edit board accepts slash-separated rows, including impossible configurations. Use the same size and 1/0 convention when transcribing a Crosses example. Arbitrary custom move shapes are unsupported.
- **Analysis** shows computation time, plan or improving prefix, statistics and the preview. L and D are light and dark counts. XOR records the last actual board change. The CPU plan refers to the start of the match. A solved plan still needs to be played. Stuck means local failure. Exhausted without solution is an exact impossibility result. Cancelled drops pending work. Proven optimal means a solution and a minimum proof.
- **Search tree** shows up to 600 chronological events plus the retained solution nodes. Scroll both ways. Read p as parent ID (0 for root), d as decision depth, lb as lower bound and inf as no incumbent. Markers >, * and ! show the preview path, retained solution and rejected nodes. Search events are separate from scored moves. **Graphs** shows the human cell graph and a reversible edge from the current state for the highlighted cell. On larger grids the two states occupy separate lines.

## Mapping and derivation

Input is a square binary grid and a method. N = side squared. At most 36 bits fit in a small integer. Bit 0 is the top left. Printed grids read least significant bit first. Internally index i starts at 0. Output is a legal click list, status, statistics and trace. Each press costs one. Feasibility asks for any solution. Optimality asks for the fewest presses.

The cell graph stores orthogonal adjacency lists. Mask m_i adds the vertex itself. On 3 x 3, corner 1 toggles {1,2,4}, edge 2 toggles {1,2,3,5} and centre 5 toggles {2,4,5,6,8}. The state graph has at most 2^N binary boards. Generate its neighbours on demand by s' = s XOR m_i. Each edge is reversible. Reachable differences form the span of the masks, which can be smaller than the entire space. For example the independent 4 x 4 BFS reaches 4096 states from the goal.

Over GF(2), A has column i equal to mask m_i. The binary vector x indicates press parity. With start s and all-ones goal g, A x = s XOR g. Minimize the number of ones in x. Identical presses cancel and XOR commutes. Every shortest route thus uses each cell at most once, in any order. In the decision tree, (next index, state, cost) has skip and press children. Skip changes only the index and is not a state-graph move.

On the trap, s = 100/011/011 and g = 111/111/111. The target 011/100/100 equals 111/010/000 XOR 100/110/100, the columns for 2 and 4. Thus x = 010/100/000. Pressing 2 gives 011/001/011, then 4 reaches g. No single mask equals the target.

## Algorithm guarantees and costs

Use constant-cost integer masks for these sizes. For unbounded N, account for the machine words per integer in XOR, bit count, storage and comparison. Grid construction costs O(N) time and words because degree is at most four. Each Board stores O(H) history entries for H clicks. Results take O(N) for moves and the retained path, plus the trace. Worker timing includes search, trace creation and solution replay. It excludes UI rendering, queue wait and playback.

| Method | Core time bound | Auxiliary space before trace |
|---|---|---|
| R1 Greedy | O(N²) | O(N) |
| R1 Backtracking, Branch and Bound | O(2^N + N²) | O(N) |
| R2 Divide and Conquer | O(N 2^ceil(N/2)) | O(2^ceil(N/2) + N) |
| R3 Dynamic Programming | O(N + sum of previous layer sizes), expected | O(N + peak layer size) |

**Greedy** computes lit(after) minus lit(before) for N candidates and takes the first maximum only if positive. Every accepted step increases lit count by at least one, so at most N steps and one stall scan. It can miss a solution. There is no fallback.

**Tree policies** precompute suffix unions in O(N). If any remaining dark bit is outside the union, reject. Otherwise recurse skip first and press second, restoring the move stack on return. Every subset has a path. A goal prefix needs no further presses. Backtracking stops there. Branch and Bound retains the cheapest verified path and cuts when used + ceil(dark/5) >= incumbent. One press can fix at most five dark cells. The cut cannot hide a strict improvement. At most 2^(N+1)-1 nodes obey T(n) <= 2T(n-1) + O(1) apart from solution copying. At most N+1 strict improvements cost O(N) each. Depth, masks, stacks and replay are linear. Pruning preserves an exponential general upper bound. The exhaustive minimum benchmark deliberately checks every leaf and is limited in measurements to 3 and 4.

**Divide and Conquer** splits click choices into a=floor(N/2) and b=N-a. Enumerate both halves recursively with include/exclude XOR. Even a cell across the split can change. Every solution partitions into effects L,R where R = s XOR g XOR L. Hand-written merge sort orders the right table by (effect,cost). Lower-bound binary search returns its cheapest match. Retain the cheapest combined witness. For example input costs 4 and 1 with equal effect 3 must return 1 (test_sorting.py). Sorting B <= 2^b rows uses T(B)=2T(B/2)+O(B), O(B) peak temporary space. Stream up to 2^a left rows, each with O(log(B+1)) lookup plus constant overhead. Both recursions together visit O(2^b) nodes. Decode press bits in O(N). On 5 and 6 we traverse inward from opposite ends and drop a half prefix only if a mismatched cell is untouched by all remaining and opposite masks.

**DP** stores (minimum cost, press bits) for each reachable XOR effect d. D_0(0)=0 and other entries start infinite. With one-based masks, D_i(d)=min(D_(i-1)(d),1+D_(i-1)(d XOR m_i)). Each subset either skips or presses the new cell. More expensive prefixes with equal effect have identical future options and can be discarded. Two rolling dictionaries save all earlier layers' storage. For R_i retained effects, two expected constant-time updates per previous entry give O(N 2^N) as a loose bound, O(2^N + N) peak space. Decode the target witness in O(N). On 5 and 6 we discard effects whose outstanding target bits fall outside the remaining union. This cannot discard a solution. Entries counts insertions across layers including the initial zero, while peak counts a single layer.

**Instrumentation** keeps K <= 600 events plus O(N) path records. Tree events use O(K) words for fixed-size fields plus messages. Formatting indices adds digits. Greedy can store N gains per event, O(KN) displayed values. Divide and Conquer includes O(N) formatting per lookup in its bound. Rendering a tree adds O((K+N)N) characters for boards and indentation. The exhaustive routine is for small-board testing only.

## Recorded examples

| Fixture | Observed outcome |
|---|---|
| 111/111/111 | All methods need zero moves |
| 101/000/101 | Cell 5 solves |
| 100/011/011 | Greedy takes 1 to 010/111/011 and stalls. First solution takes 31 nodes. Bound takes 33 vs 1023 full nodes, optimum 2 then 4 |
| 0011/0111/0111/0011 | First solution uses 8 clicks. Bound proves 1 and 13 in 147 nodes vs 131071 full nodes |
| 0111/1111/1111/1111 | Exact methods prove unreachable. Greedy stalls immediately |
| 6 x 6, seed 42 | Greedy stalls after 4. All three minimizers return 18. DP peaks at 64 effects |

Run `py measure.py` to replace measurements.json with five-run medians. Machine-specific timings vary. The same board, search policy and node definition matter more than tiny timing differences.

## Files and troubleshooting

- model.py owns geometry and history. match.py owns turns. main.py and visuals.py own Tk and Canvas. strategies.py connects the five choices to records.py.
- greedy.py and search.py implement Review 1. halves.py, sorting.py and combine.py implement Review 2. dynamic.py implements Review 3. test_*.py includes independent oracles.
- The team guide can be rebuilt from this folder using `py -m pip install reportlab` then `py make_guide.py` with the same interpreter. Only this optional document build uses ReportLab.
- If py is missing, try python. For a missing _tkinter module, modify the Python installation to include Tcl/Tk. Extract all files together before launching. Maximize at high display scaling. Scroll the tree horizontally for deep paths. A projection area of at least 1000 by 645 logical pixels plus window chrome is recommended.
- The tree preview can be truncated. Counts still cover the full run. Scores are local and disappear when the app closes. The reference game has other shapes and controls that are outside this adaptation.

## References

[Simon Tatham's Flip rules](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/flip.html) and [playable reference](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/js/flip.html) informed the Crosses mechanic. [TechLearnr4S / SLITHERLINK](https://github.com/TechLearnr4S/SLITHERLINK) inspired separation of model, CPU demonstrations and documentation. Flip Lab uses original code, teaching diagrams and a two-player adaptation. No external source or art is bundled.
