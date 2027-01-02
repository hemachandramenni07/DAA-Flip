"""Recreate the classroom comparison. No UI or playback delays."""
import json
from statistics import median
from pathlib import Path
from core_algorithms.model import parse, DEMOS, labels, Grid
from core_algorithms.records import solve
from core_algorithms.strategies import MENU
from core_algorithms.search import exhaustive


def measure():
    """Take the median of five independent timed runs per fixture."""
    rows = []
    for name in [*DEMOS, "6x6 seed 42"]:
        grid, state = parse(DEMOS[name]) if name in DEMOS else (Grid(6), Grid(6).generate(42))
        methods = list(MENU.values())
        if grid.side <= 4:
            methods.append(exhaustive)
        for method in methods:
            runs = [solve(method, grid, state) for _ in range(5)]
            r = runs[0]
            rows.append(dict(board=name, solver=method.__name__, status=r.status,
                             moves=labels(r.moves), clicks=len(r.moves), stats=r.stats,
                             median_ms=round(median(sample.ms for sample in runs), 4)))
    return rows


if __name__ == "__main__":
    Path(__file__).with_name("measurements.json").write_text(json.dumps(measure(), indent=2), encoding="utf8")
    print("Updated measurements.json")
