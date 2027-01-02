# Team file map

Use the project root as the starting point. These are assignments for presenting and reviewing the code. Git history records who changed each file. Follow course rules for disclosing assistance.

| Presenter | Files and responsibility | Checks |
| --- | --- | --- |
| Sri Varshini S, CB.SC.U4CSE25057 | `core_algorithms/model.py` for masks, generation and history. `core_algorithms/halves.py` enumerates half of the press choices. `docs/MILESTONES.md` maps the rubric. | `tests/test_model.py` and `tests/test_large.py` |
| M. Yasaswini, CB.SC.U4CSE25031 | `core_algorithms/greedy.py` ranks immediate gains. `core_algorithms/sorting.py` sorts effects and finds the cheapest matching row. `README.md` explains play. | `tests/test_greedy.py` and `tests/test_sorting.py` |
| M. Hemachandra, CB.SC.U4CSE25032 | `core_algorithms/search.py`, `records.py` and `combine.py` implement search, result logging and matching. `benchmarks/` contains the timed comparisons. | `tests/test_exact.py` and `docs/VERIFICATION.md` |
| P. Oviyaa, CB.SC.U4CSE25043 | `core_algorithms/dynamic.py`, `strategies.py` and `whatif.py` compute costs and forecasts. `gameplay/` and `interface/` handle matches, controls and playback. `main.py` starts the app. | `tests/test_dynamic.py`, `tests/test_game.py` and `review_materials/make_guide.py` |

Run `py -m unittest -v` from the project root. To check one module use `py -m unittest tests.test_exact -v`. Check the diff before committing. Keep schedules, speaker prompts and personal notes outside the public repository.
