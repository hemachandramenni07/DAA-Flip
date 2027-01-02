# Evaluator map

Use the solver menu to isolate each milestone. The local code includes all three. No student work history is asserted.

## Screenshot criteria • 10 marks per review

Each numbered row is worth two marks. Individual evidence remains for each student to supply in every review.

| Review | Criterion | Demonstration and evidence |
|---|---|---|
| 1.1 | Choice and model | Explain Crosses, independent boards and unit cost. README, model.py, test_model.py |
| 1.2 | Working game | VS CPU on Centre click. Take turns to a tie. match.py and test_game.GameTests.test_duel |
| 1.3 | Graph representation | Select tile 5 in Graph. Explain the reversible edge, then inspect the State-space tree. interface/game.js and test_exact.py |
| 1.4 | Greedy | Show the tie, stall and manual solution. greedy.py and test_greedy.py |
| 1.5 | Individual | Explain owned files and show real commits and test records per CONTRIBUTING.md |
| 2.1 | Improvement | Contrast 33 tree nodes with 16 left lookups and 32 sorted rows on the trap. Different units. No general speed claim |
| 2.2 | Divide and Conquer | R2 Divide and Conquer and Replay. Show the full-board complement. halves.py, combine.py and test_large.py |
| 2.3 | Sorting | Trace merge_sort and cheapest on duplicate effects. sorting.py and test_sorting.py |
| 2.4 | Analysis | Derive the merge recurrence, lookup and storage from README. Compare measurements.json |
| 2.5 | Individual | Show reviewed split, order, combination and UI changes with test evidence |
| 3.1 | Improvement | R3 Replay shows layer sizes and Stats shows peak entries. Use 6 x 6 seed 42 and compare R2 |
| 3.2 | DP | Trace two layers, effect collisions and witness decoding. dynamic.py and test_dynamic.py |
| 3.3 | Backtracking | Reuse R1 on Many solutions. Compare first cost 8 to minimum 2. search.py and test_exact.py |
| 3.4 | Analysis | Compare entries, nodes, costs and medians in measurements.json. Explain time vs memory |
| 3.5 | Individual | Show genuine final tests, explanations, reviews and authored commits |

Additional Review 1 evidence requested in the brief includes Backtracking, Branch and Bound, state-space tree, data structures and a numerical bound. Choose Branch and Bound on Greedy trap and open Replay > Decision log. Compare nodes 29 through 33 with search.py and SearchTests.test_tree. Use the shared guide for the full walkthrough.

## What If? demonstration

Use the practice Greedy trap and predict tile 3. Compare the three first gains for Review 1. For Review 2, confirm the two-move optimum independently with Divide and Conquer in Class demo. For Review 3, explain how DP calculates the minimum before and after a press. Rewind to play tiles 2 and 4. The underlying CPU match stays unchanged. See `core_algorithms/whatif.py` and `test_game.GameTests.test_forecast_trap`.

## Separate PDF rubric • 10 marks

| Two-mark criterion | Evidence to present |
|---|---|
| Mapping | State input, output, constraints, goal and cost. Walk through Grid.click and the goal mask |
| Complexity and correctness | Derive the selected solver's bound in README. Show BFS replay in SearchTests.test_distances |
| Demo | Launch main.py. Execute the trap, Centre click and Many solutions. Compare VERIFICATION.md |
| Viva | Answer independently using the guide. Explain one tie, one backtrack and one prune |
| Individual GitHub | Repository link, authentic dated commits, diffs, test outputs and reviews throughout the period. Check the live history |

Treat each scheme separately. Use dated commits and reviewed diffs as evidence of contribution.
