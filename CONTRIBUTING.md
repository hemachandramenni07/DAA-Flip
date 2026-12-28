# Proposed work and integration

| Team member | Scope |
|---|---|
| Sri Varshini S | Grid, masks, history, generation, half enumeration |
| M.Yasaswini | Greedy, tie rules, merge sort, ordering tests |
| M.Hemachandra | Exact tree search, combination, comparison |
| P.Oviyaa | Tkinter, controller, trace, graph, DP |

This generated starting point does not establish authorship. Each person should inspect, modify, test and explain their own changes, disclose tool assistance according to course requirements and use their own account. Commit only real work as it happens. Preserve review and test evidence.

## File ownership

- **Sri Varshini S** owns `model.py`, `test_model.py`, `halves.py`, `test_large.py`, `MILESTONES.md`. Start with model.py. The integration test test_large.py also needs all solver files.
- **M.Yasaswini** owns `greedy.py`, `sorting.py`, `test_greedy.py`, `test_sorting.py`, `README.md`. After model.py and records.py. Greedy tests use test_model.py.
- **M.Hemachandra** owns `records.py`, `search.py`, `combine.py`, `test_exact.py`, `measure.py`, `measurements.json`, `CONTRIBUTING.md`, `VERIFICATION.md`. Supply records.py with the model before Greedy. Combine after halves.py and sorting.py. Measure after integration.
- **P.Oviyaa** owns `main.py`, `match.py`, `visuals.py`, `strategies.py`, `dynamic.py`, `test_dynamic.py`, `test_ui.py`, `make_guide.py`, `Flip_Review_1_Team_Guide.pdf`, `Start Flip Lab.bat`. Integrate the menu and UI after all solver modules. Rebuild the guide after measure.py.

## Working on the public repository

1. Clone [DAA-Flip](https://github.com/hemachandramenni07/DAA-Flip) or update your existing checkout with `git pull --ff-only` on `main`. Keep your reference ZIP outside the working checkout.
2. Put the assigned files at the repository root alongside `README.md`. Leave the day folders, personal schedules and ZIPs out of the repository. Review each change and run the checks for the available modules before committing. For the shared result contract, run `py -c "from records import Result; assert not Result().moves"`.
3. Branch off the updated main for each real change. Suggested merge order is model, Greedy and search, then UI. For a Review 1-only build, initially register only the first three methods in strategies.py. Add the later imports and entries when their modules land. Run a focused test before each merge. Reserve tests requiring the complete menu for integration.
4. For Review 2 merge halves and sorting before combination and menu integration. For Review 3 merge DP and registration before the large-board integration checks. Keep one owner per file, review one another's changes and run the full suite after integration. Preserve individual commit authors and do not backdate, impersonate or split unchanged generated files into artificial activity.

## Ordered follow-up work

These are suggestions for future coding, with example commit subjects to use only after doing the work. Run commands from an integrated folder unless doing the smaller checks first.

### Sri Varshini S
1. **R1 / model**. Review Grid and Board after the result contract. Add an adjacency symmetry assertion and a regression for history after repeated clicks. Run `py -m unittest test_model`. Suggested subject “Check adjacency symmetry and repeated history”.
2. **R2 / split**. Compare partials to direct enumeration on a second fixture and expose a count of surviving left rows. Coordinate the counter with combine.py. Run `py -m unittest test_large`. “Verify half effects against direct toggles”.
3. **R3 / validation**. After DP lands, extend row chasing to a documented unreachable 5 x 5 case, confirm impossibility and update the milestone map. Run `py -m unittest test_large test_dynamic`. “Add an impossible five-row regression”.

### M.Yasaswini
1. **R1 / greedy**. Review model.py and records.py. Show all tied winning indices in the trace and check lowest-index selection for every 3 x 3 state. Run `py -m unittest test_greedy`. “Explain every winning gain tie”.
2. **R2 / sorting**. Add comparison counters to merge_sort and cheapest, preserve ordering and check empty and equal-cost groups. Run `py -m unittest test_sorting`. “Measure merge and lower-bound comparisons”.
3. **R3 / comparison**. Add a small repeatable test counting Greedy stalls by optimal BFS distance. Check DP coverage and document the distribution in README. Run `py -m unittest test_greedy test_dynamic`. “Group local stalls by BFS distance”.

### M.Hemachandra
1. **R1 / search**. Review records.py with the group. Add a test reconstructing every incumbent from its parent chain, including a bound equality cut. Coordinate with model.py. Run `py -m unittest test_exact`. “Verify incumbent paths and equality pruning”.
2. **R2 / join**. After both halves and ordering are ready, record matched left and right XORs separately and assert their XOR equals the target. Run `py -m unittest test_exact test_sorting`. “Expose complementary effects in join traces”.
3. **R3 / analysis**. Add a controlled suffix-only minimum policy to isolate the numerical bound's impact. Measure against DP and first-feasible search. Run `py measure.py` and `py -m unittest -v`. “Separate feasibility cuts from bound cuts”.

### P.Oviyaa
1. **R1 / interface**. After model and search, add a keyboard shortcut for CPU step and a test that pressing it out of turn costs zero. Review match.py, visuals.py and main.py. Run `py -m unittest test_ui.InterfaceTests.test_duel`. “Add keyboard CPU step with turn guard”.
2. **R2 / integration**. After combine.py, add a searchable jump to the first matching trace event. Check it never changes the board. Run `py -m unittest test_ui test_sorting`. “Jump to the first matching pair”.
3. **R3 / DP**. Add per-layer collision counts in dynamic.py and show them in Analysis. Check rolling witnesses by replay, integrate strategies.py and rebuild the shared guide after measurement. Run `py -m unittest test_dynamic test_ui`. “Explain duplicate DP effects by layer”.

For each review retain the actual branch or change link, before/after behaviour, commands and outcomes, peer feedback and the student's own explanation. Check attribution with the repository history and individual diffs.
