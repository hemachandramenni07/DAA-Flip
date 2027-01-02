"""Run py -m benchmarks.review_benchmark from the project root."""
from pathlib import Path
import csv
from statistics import median

from core_algorithms.model import Grid
from core_algorithms.records import solve
from core_algorithms.search import minimum, exhaustive, bounded
from core_algorithms.dynamic import dynamic

def compare():
    for n in (3, 4, 5, 6):
        grid = Grid(n)
        state = grid.generate(42)
        optimum = len(solve(dynamic, grid, state).moves)
        methods = ([exhaustive] if n <= 4 else []) + [minimum, bounded]
        times = {f: [] for f in methods}
        nodes = {}
        for rep in range(6):
            for f in (methods if rep % 2 == 0 else methods[::-1]):
                r = solve(f, grid, state)
                assert r.status == "proven optimal" and len(r.moves) == optimum
                previous = nodes.setdefault(f, r.stats["nodes"])
                assert previous == r.stats["nodes"]
                if rep:
                    times[f].append(r.ms)
        for f in methods:
            yield [n, n*n, grid.show(state), f.__name__, optimum, nodes[f],
                   round(median(times[f]), 5), *(round(t, 5) for t in times[f])]

if __name__ == "__main__":
    with Path(__file__).with_name("review_runs.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["side", "tiles", "board", "method", "minimum", "visits",
                         "median_ms", "ms_1", "ms_2", "ms_3", "ms_4", "ms_5"])
        for row in compare():
            print(row)
            writer.writerow(row)
