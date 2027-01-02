# How to read the results

From the project root run `py -m benchmarks.review_benchmark` to regenerate `review_runs.csv` in a working copy. Preserve the original for the slide values. Use `py -m benchmarks.measure` separately for the named game demonstrations in `measurements.json`.

## Slides 8 and 12

Each row in `review_runs.csv` contains the exact input, method, minimum presses, visits, median runtime in milliseconds and five individual timings. The code warms each method once and alternates the order of execution. Python 3.12 on Windows produced these results. Elapsed time includes solver logging and verification of the returned moves. It excludes screen animation. Repeated trials can vary.

All methods in this file prove a minimum. The experiment checks the route cost against dynamic programming. A visit means entering `visit`, including goals and rejections. Returns do not add a visit. All methods use the same row order and try skip first.

- `exhaustive` tests every subset. Its 2^(N+1) - 1 nodes make it unsuitable for the larger boards, so it runs only at 3 × 3 and 4 × 4.
- `minimum` is backtracking with infeasible branches removed. It finishes solved branches and checks the remaining siblings. It has no cost cutoff.
- `bounded` adds a cost cutoff using the best solution found so far. This pays off when a good solution appears early and the lower bound rules out many partial routes.

The in-game Backtracking option stops at the first solution. Its times in `measurements.json` answer a different question. On Many solutions its first route takes eight presses, while the minimum is two.

## Interpretation

On the seed-42 4 × 4 board, visits drop from 131,071 to 383 to 89. The three methods all return four presses. On 6 × 6, visits drop only from 3,575 to 3,489. Their measured medians of 9.42 and 9.45 ms are too close to claim a reliable speed advantage. Each size uses one generated board. These observations describe those positions, not an average across all puzzles.
