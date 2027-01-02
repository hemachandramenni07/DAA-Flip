# Core algorithms

Run `py -m core_algorithms` from the folder **containing** this directory. This works with Python 3.11+ without the game, browser or third-party packages. It prints the Greedy trap solution, the two tree excerpts from slides 7 and 11, the What If comparison and the updates on Many solutions. Each file link opens the implementation.

| Question | Open | Key definitions |
| --- | --- | --- |
| What does a press change? | [model.py](model.py) | `Grid`, `Grid.click`, `parse`, `Board.play` and `Board.history` |
| Which algorithm runs? | [strategies.py](strategies.py) | `MENU` links the five CPU choices to Python functions. |
| Where do timings and event records come from? | [records.py](records.py) | `solve`, `Event` and `Result.log` |
| Which tile gives the biggest immediate gain? | [greedy.py](greedy.py) | `gains`, `greedy` |
| When can we stop searching? | [search.py](search.py) | `backtrack`, `exhaustive`, `minimum`, `bounded` and nested `visit` |
| How do we divide the choices? | [halves.py](halves.py) | `partials` enumerates the effect of each half on the entire board. |
| Which right half is cheapest? | [sorting.py](sorting.py) | `merge_sort`, `cheapest` |
| How do the halves fit? | [combine.py](combine.py) | `divide` matches complementary XOR effects. |
| Which partial paths can we reuse? | [dynamic.py](dynamic.py) | `dynamic` stores the lowest cost for each effect. |
| How much does a prediction cost? | [whatif.py](whatif.py) | `forecast`, nested `branch` and the suffix cache |

## Model and invariant

Let N be the number of tiles on a square board of side 3 to 6. One bit represents each tile, beginning at the top left with bit zero. Tile numbers in the game begin at one. The mask for a press includes the tile and its existing horizontal and vertical neighbours. A press applies XOR. Every mask cancels itself in pairs and all masks commute. Every minimum route therefore has a representative that considers each tile exactly once, either skipping or pressing it.

The search target is the XOR of the starting board and the all-lit goal. A set of presses is feasible if its combined mask equals that target. The objective is to minimise its number of presses. For the Greedy trap, `100/011/011`, pressing tile 2 gives `011/001/011` and tile 4 finishes. No single mask matches the target. The editor can also accept unreachable boards. A Greedy stall alone cannot establish impossibility.

## Four search policies

All four policies try skip before press. Each entry to `visit` counts once, including a rejected node or goal. A return event does not count as another node. The suffix array uses OR to collect tiles that some remaining press could touch. If a dark tile lies outside that union, no continuation can solve it. Being inside the union is necessary but does not guarantee feasibility.

| Policy | Objective | When the search stops |
| --- | --- | --- |
| `backtrack` | Find any route | Stops at its first solution. This is the menu choice. |
| `exhaustive` | Prove a minimum | Visits every leaf and every internal node, even under solved prefixes. For small benchmarks only. |
| `minimum` | Prove a minimum | Rejects unreachable states and ends solved branches. Continues with siblings without using a cost bound. Benchmark only. |
| `bounded` | Prove a minimum | Also cuts a branch if its best possible cost cannot improve the current answer. |

If d tiles remain dark after p presses, every completion costs at least p + ceil(d/5). A move can light at most five dark tiles. Once a solution of cost B exists, a lower bound of B or more cannot yield a shorter route. Ties can be cut because we need only one minimum solution. Node 30 of Greedy trap has an unreachable dark tile. Node 31 sets B to 2. Node 32 has p = 2 and d = 7, so its bound is 4. Node 33 ties B at 2.

## Additional strategies

Greedy evaluates net light gain and takes the first maximum only when positive. Divide and Conquer splits the press indices. For left effect L, the right effect must be target XOR L. Sorting by effect, then cost, lets a lower-bound binary search find the cheapest matching row. Dynamic Programming processes one tile per layer. To create effect e, either skip the tile and keep its previous cost or press it and add one to the previous cost of e XOR mask. Retaining only the cheaper route is safe because later choices depend on the effect and layer.

What If compares a prediction with Greedy and a minimum solution. The cost of choosing a first move is 1 + minimum remaining - starting minimum. An alternative optimal move also earns credit. Red marks a Greedy stall, orange a longer finish and green a shortest finish. The live match is separate.

## Complexity and measurement

For 9 to 36 bits, count a mask operation as constant time. Greedy takes O(N²) time. The binary search tree has at most 2^(N+1) - 1 visits and needs O(N) stack space. The meet-in-the-middle solver uses O(N 2^ceil(N/2)) time and O(2^ceil(N/2) + N) space. DP takes at most O(N 2^N) expected time and O(2^N + N) space with dictionary operations. These bounds exclude diagnostic text. The log retains at most 600 events and separately stores a solution path.

In the full project, run `py -m benchmarks.review_benchmark` from the root. Use `benchmarks/review_runs.csv` for the common-objective charts. The demo timings in `benchmarks/measurements.json` include the first-answer policy and serve a different purpose.

## References

- [NIST Dictionary of Algorithms and Data Structures, Backtracking](https://xlinux.nist.gov/dads/HTML/backtrack.html)
- [NIST Dictionary of Algorithms and Data Structures, Branch and bound](https://xlinux.nist.gov/dads/HTML/branchNbound.html)
- [Simon Tatham, Flip rules](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/flip.html)
