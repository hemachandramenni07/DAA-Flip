"""Review 2. Meet in the middle across click choices, not board regions."""
from core_algorithms.halves import partials
from core_algorithms.sorting import merge_sort, cheapest
from core_algorithms.model import cells, labels
from core_algorithms.records import Event


def divide(grid, state, out):
    """Combine compatible full-board effects and retain the cheapest pair."""
    target = state ^ grid.goal
    mid = grid.n//2
    left, right = range(mid), range(grid.n-1, mid-1, -1)
    out.stats.update({"half nodes": 0, "half cuts": 0, "lookups": 0, "matches": 0})
    table = merge_sort(list(partials(grid, right, left, target, out)))
    out.stats["sorted rows"] = len(table)
    out.log(Event("sort", f"Split {mid} + {grid.n-mid}. Sorted {len(table)} right rows by effect then cost.", state))
    best = None
    for effect, cost, chosen in partials(grid, left, right, target, out):
        out.stats["lookups"] += 1
        need = target ^ effect
        row = cheapest(table, need)
        if row is None:
            out.log(Event("miss", f"No right effect {grid.show(need)}.", state ^ effect))
            continue
        out.stats["matches"] += 1
        total = cost + row[1]
        note = f"Left {labels(cells(chosen))}. First match {labels(cells(row[2]))}. Cost {cost} + {row[1]}."
        out.log(Event("match", note, state ^ effect ^ row[0], cost=total))
        if best is None or total < best:
            best, bits = total, chosen | row[2]
    if best is not None:
        out.moves = cells(bits)
        out.stats["incumbent"] = best
        out.status = "proven optimal"
