"""Run py -m core_algorithms from the containing folder. No UI needed."""
from core_algorithms.model import DEMOS, parse, labels
from core_algorithms.records import solve
from core_algorithms.search import bounded, minimum, exhaustive
from core_algorithms.strategies import MENU
from core_algorithms.whatif import forecast


def demonstrate():
    grid, start = parse(DEMOS["Greedy trap"])
    print("Greedy trap", grid.show(start))
    for method in [*MENU.values(), minimum, exhaustive]:
        result = solve(method, grid, start)
        print(f"{method.__name__:12} {result.status:18}  tiles {labels(result.moves):10} "
              f"visits {result.stats.get('nodes', '-')}")
    result = solve(bounded, grid, start)
    print("\nBranch and Bound decision log")
    for e in result.trace:
        if e.kind != "return" and e.node in (5, 6, 7, 8, 9, 28, 29, 30, 31, 32, 33):
            print(f"#{e.node:<2} {e.decision:8} {grid.show(e.state)}   {e.note}")
    print("\nWhat If, prediction on tile 3")
    for b in forecast(3, start, 2)["branches"]:
        length = len(b["moves"])
        unit = "press" if length == 1 else "presses"
        print(f"First tile {b['moves'][0]+1}, extra {b['extra']}, "
              f"{b['outcome']} after {length} {unit}")
    grid, start = parse(DEMOS["Many solutions"])
    r = solve(bounded, grid, start)
    print("\nMany solutions, improvements")
    for event in r.trace:
        if event.kind == "goal":
            print(f"#{event.node}   {event.cost} presses")
    print("Minimum route", labels(r.moves))


if __name__ == "__main__":
    demonstrate()
