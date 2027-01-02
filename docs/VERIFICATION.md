# Glow Reef verification

The integrated local project was checked on Windows with Python 3.12. Run `py -m unittest -v` from the source root. The 25 tests cover the board, five solvers, four modes and classroom examples. They run independently of the visual checks.

## Automated checks

The board oracle uses a direct Manhattan-distance toggle. Breadth-first search checks all 512 starting states on 3 x 3 and a sample on 4 x 4. Row chasing checks 13 starts each on 5 x 5 and 6 x 6. These larger-board tests are sampled. Exact results are replayed and checked against the independent oracle.

The six original tests in `tests/test_game.py` exercise autonomous playback on every supported board size, a blocked out-of-turn click, Greedy stalling in VS CPU, classroom comparisons without changing the board, undo and redo, impossible configurations and tile 36.

Five forecast tests in the same module cover the Greedy trap, an immediate stall, equally short first picks, replay through tile 36, isolation from all three live modes, solved and unreachable boards, and invalid inputs.

## Visual checks and demonstration

The packaged Windows game was launched after extraction. Interactive checks covered hypothetical branch previews, undo, automatic CPU replies, decision replay, cell adjacency and the two Class demo examples. Watch CPU solved First spark using four moves. On a 6 x 6 puzzle it could pause and advance by one move.

In the new What If overlay, practice tile 3 on Greedy trap showed +2 extra moves. Replay ended with two solved boards and a Greedy stall. First press restored the initial comparison. Continue updated only the practice board. Back restored the opening score, and closing returned to First spark at zero moves.

To rehearse, select Class demo and compare Greedy trap and Many solutions. Open Replay to inspect solver decisions. Select Stats to inspect the timing and binary XOR transition. Timings in `benchmarks/measurements.json` use five-run medians from `py -m benchmarks.measure`. They vary across machines. Check text size and keyboard controls on the classroom projector separately.
