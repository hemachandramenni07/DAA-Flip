# Flip Lab · Glow Reef

Design and Analysis of Algorithms lab, Amrita Vishwa Vidyapeetham, Coimbatore.

From this folder run `py main.py`, or double-click **Start Flip Lab.bat**. Python 3.11+ is sufficient for the game. Run all module commands from this same folder.

| Folder | What to open |
| --- | --- |
| [core_algorithms](core_algorithms/README.md) | Grid masks, all five solvers, sorting, the measurement baseline and What If calculations |
| [gameplay](gameplay/) | `controller.py` receives actions and selects plans. `match.py` manages independent boards and turns. |
| [interface](interface/) | `index.html`, `game.js` and `style.css` run the board, graph and replay. `whatif.js` and `whatif.css` handle predictions and time travel. |
| [tests](tests/) | Seven test modules, including independent shortest-path checks and game regression tests |
| [benchmarks](benchmarks/) | Demo measurements and a separate comparison with a common minimum-press objective |
| [review_materials](review_materials/) | Team guide and the script that builds it |
| [docs](docs/CONTRIBUTING.md) | Four-member file map, assessment milestones and test record |

**For the review** choose Greedy trap. Compare Greedy with Branch and Bound. In Replay open Decision log to inspect nodes 29–33. The right-hand state-space tree previews legal moves. Replay follows the solver’s actual skip and press choices.

### Commands

```text
py -m unittest -v
py -m benchmarks.review_benchmark
py -m benchmarks.measure
py -m review_materials.make_guide
```

The last command needs ReportLab. The two benchmark commands replace their own data files. Use a working copy if you want to preserve the measured run used in the presentation. The benchmark uses the same objective for all methods, including a minimum-search variant of backtracking. The game’s Backtracking menu choice still returns the first answer.

An offline Flip puzzle with an interactive state-space tree for the Design and Analysis of Algorithms lab. The puzzle uses the cross-shaped move described in [Simon Tatham's Flip rules](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/flip.html). The art, controls, classroom comparisons and four game modes are original to this version.

## Run

From the extracted source directory with Python 3.11 or newer, run `py main.py` or `python main.py`. There are no additional packages to install for play. The window runs in Microsoft Edge on Windows or your default modern browser if Edge is unavailable. Assets, fonts, game state and solver runs are local. Each launch binds an ephemeral port on 127.0.0.1 with a fresh URL. The local server exits after roughly 150 seconds without a heartbeat. Reopen the launcher after a long suspension. No account, remote service or external CDN is required.

For local development run `py main.py --serve` and open the printed address. Ctrl+C stops that server. To check the logic run `py -m unittest -v` from this directory.

## Play and present

Aqua means light. Press a tile to flip it and orthogonally adjacent tiles. Try to light every tile with as few clicks as possible. Use the arrow keys to focus a tile and Space or Enter to flip it.

- **Solo play** recalculates a plan at each move. Undo and redo are available. Hints and tree previews have no effect on your score.
- **VS CPU** runs independent boards with the same starting position. The human begins each round. Toggle Auto off for manual CPU replies. Once one player finishes, the other may continue. If the CPU stalls, the human wins by finishing. Equal completed scores tie.
- **Watch CPU** replays a fixed plan on the large board. Starting from Greedy selects Dynamic Programming to avoid an immediate stall. Choose Greedy explicitly in this mode to demonstrate its stopping rule. Reset and solver changes restart playback. Use Pause and Step to pace the demonstration.
- **What If?** opens The Butterfly Effect above a blurred copy of the game. Play a prediction challenge on the current board, return to a position before a live move, or select the Greedy trap practice puzzle. Close with Esc or the cross to go back. Automatic play resumes if it was running.
- **Class demo** computes results for two small examples independently of your match. Load a solver to start that example in Solo play.
- **State-space tree** shows up to three legal successor states at a time. Page through all tiles or drill down to follow a hypothetical sequence. Use the top arrows or click the move number for past states. The chosen route is shown in mint. Several paths can reach the same state.
- **Replay** walks through the selected solver's actual recorded events. Tree search includes the solution path and a chronological log. Up to 600 events are kept, plus the solution path. Stats shows the time, storage bounds, plan, counters and last XOR transition. Graph shows the player's cell adjacency graph.
- **Grid and Type** support 3 to 6 rows. Random picks a fresh seed. New puzzle increments it. Use Seed & editor for deterministic generation or custom slash-separated rows such as `100/011/011`.

## What If? classroom walkthrough

1. Open **What If?** and choose **Practice · Greedy trap** in Puzzle. Ask the class which tile starts a shortest route. Press **3**.
2. Pause or choose **First press**. All three branches start from the same board. Your tile 3 and Greedy’s tile 1 both add a light, while tile 2 adds none.
3. Use the slider or Replay. Greedy stalls after one press. Tile 3 needs three more moves even with a shortest finish. Dynamic Programming (DP) solves in two total presses, 2 then 4.
4. **Try another** discards a preview. **Continue** records only your first tile on the practice copy. Use **Back** or **Time travel** to revisit the root, play 2 then 4, and compare the scores. Earlier branches stay selectable. Your live board, history and CPU plan are untouched.
5. The Butterfly score is the percentage of accepted choices that start a shortest route. Different equally good choices earn the same credit. The mistake meter adds the excess moves along that path. Rewinding restores both values. Practice history lives in memory and resets on reload or when opening a different live position.

The table separates the first press from the full route. For a board `s` and chosen successor `t`, the extra cost is `1 + d(t) - d(s)`, where `d` is the exact minimum from DP. Your route uses DP after your first pick. Greedy keeps using its own rule. A red branch means Greedy stalled, even if DP could still finish. Orange denotes a longer solution and green a shortest solution. An unreachable custom board has no minimum, so it receives no score.

`core_algorithms/whatif.py` calls DP at most three times per prediction and runs Greedy once. It reuses common first picks. `interface/whatif.js` stores practice paths separately and `interface/whatif.css` styles the focused comparison. The original move graph, solver selector and decision log remain available outside the overlay.

## Implementation

The original Python solver modules remain the source of decisions. `core_algorithms/model.py` stores bit masks and history, `gameplay/match.py` controls turns, and `core_algorithms/records.py` verifies solutions by replay. `core_algorithms/strategies.py` registers the five solver choices. `gameplay/controller.py` manages the session, classroom examples and local window. The files under `interface/` implement the interface. Client previews use BigInt for XOR to preserve all 36 tile positions.

| Approach | Modules | Result |
| --- | --- | --- |
| Greedy | greedy.py | Biggest strictly positive gain with the first tie winning. Can stall. |
| Backtracking | search.py | First feasible set of presses, with suffix pruning. |
| Branch and Bound | search.py | Minimum presses using the lower bound of one click per five remaining dark tiles, rounded up. |
| Divide and Conquer | halves.py, sorting.py, combine.py | Minimum-cost complementary XOR effects matched by merge sort and binary search. |
| Dynamic Programming | dynamic.py | Cheapest witness per effect in two rolling layers. |

The 25 automated tests cover solver correctness and game logic. Visual controls are checked separately in the running app. For a Windows rebuild, install PyInstaller and run `py -m PyInstaller --onefile --windowed --name "Flip Lab - Glow Reef" --icon interface/reef.ico --add-data "interface;interface" main.py` from this directory.

Nunito and Lilita One are bundled under their respective SIL Open Font Licenses in the web directory.

## Team responsibilities

| Member | Assigned work |
| --- | --- |
| Sri Varshini S | Board model, masks, history, half enumeration and independent checks |
| M.Yasaswini | Greedy gain rules, stable merge sort, tests and documentation |
| M.Hemachandra | Shared results, exact search, combination and measurements |
| P.Oviyaa | Match controller, Glow Reef web interface, Watch CPU, What If, dynamic programming and guide |

See [contribution details](docs/CONTRIBUTING.md), [review map](docs/MILESTONES.md) and [test record](docs/VERIFICATION.md). Roles describe assignments. Use the [repository history](https://github.com/hemachandramenni07/DAA-Flip/commits/main/) to verify individual contributions.

On Windows you can also run **Start Flip Lab.bat**. Keep the entire `interface/` folder beside `main.py`. To refresh the measurements, run `py -m benchmarks.measure`. To rebuild the optional course handbook, install ReportLab and run `py -m review_materials.make_guide`.

## Mapping and derivation

Input is a square binary grid and a method. N = side squared. At most 36 bits fit in a small integer. Bit 0 is the top left. Printed grids read least significant bit first. Internally index i starts at 0. Output is a legal click list, status, statistics and trace. Each press costs one. Feasibility asks for any solution. Optimality asks for the fewest presses.

The cell graph stores orthogonal adjacency lists. Mask m_i adds the vertex itself. On 3 x 3, corner 1 toggles {1,2,4}, edge 2 toggles {1,2,3,5} and centre 5 toggles {2,4,5,6,8}. The state graph has at most 2^N binary boards. Generate its neighbours on demand by s' = s XOR m_i. Each edge is reversible. Reachable differences form the span of the masks, which can be smaller than the entire space. For example the independent 4 x 4 BFS reaches 4096 states from the goal.

Over GF(2), A has column i equal to mask m_i. The binary vector x indicates press parity. With start s and all-ones goal g, A x = s XOR g. Minimize the number of ones in x. Identical presses cancel and XOR commutes. Every shortest route thus uses each cell at most once, in any order. In the decision tree, (next index, state, cost) has skip and press children. Skip changes only the index and is not a state-graph move.

On the trap, s = 100/011/011 and g = 111/111/111. The target 011/100/100 equals 111/010/000 XOR 100/110/100, the columns for 2 and 4. Thus x = 010/100/000. Pressing 2 gives 011/001/011, then 4 reaches g. No single mask equals the target.

## Algorithm guarantees and costs

Use constant-cost integer masks for these sizes. For unbounded N, account for the machine words per integer in XOR, bit count, storage and comparison. Grid construction costs O(N) time and words because degree is at most four. Each Board stores O(H) history entries for H clicks. Results take O(N) for moves and the retained path, plus the trace. Solver timing includes search, trace creation and solution replay. It excludes UI rendering, local transport and playback.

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

**Instrumentation** keeps K <= 600 events plus O(N) path records. Tree events use O(K) words for fixed-size fields plus messages. Formatting indices adds digits. Greedy can store N gains per event, O(KN) displayed values. Divide and Conquer includes O(N) formatting per lookup in its bound. The tree renders the selected position and up to three successor boards at a time. The exhaustive routine is for small-board testing only.

## Recorded examples

| Fixture | Observed outcome |
|---|---|
| 111/111/111 | All methods need zero moves |
| 101/000/101 | Cell 5 solves |
| 100/011/011 | Greedy takes 1 to 010/111/011 and stalls. First solution takes 31 nodes. Bound takes 33 vs 1023 full nodes, optimum 2 then 4 |
| 0011/0111/0111/0011 | First solution uses 8 clicks. Bound proves 1 and 13 in 147 nodes vs 131071 full nodes |
| 0111/1111/1111/1111 | Exact methods prove unreachable. Greedy stalls immediately |
| 6 x 6, seed 42 | Greedy stalls after 4. All three minimizers return 18. DP peaks at 64 effects |

Run `py -m benchmarks.measure` to replace measurements.json with five-run medians. Machine-specific timings vary. The same board, search policy and node definition matter more than tiny timing differences.
