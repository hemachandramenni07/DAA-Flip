"""Review 3. Rolling minimum-cost tables with compact witnesses."""
from core_algorithms.records import Event
from core_algorithms.model import cells


def dynamic(grid, state, out):
    """For each effect, retain the cheapest subset that produces it."""
    target = state ^ grid.goal
    future = [0] * (grid.n+1)
    for i in reversed(range(grid.n)):
        future[i] = future[i+1] | grid.masks[i]
    previous = {0: (0, 0)}
    stats = out.stats
    stats.update(entries=1, peak=1, transitions=0, discarded=0)
    for i, mask in enumerate(grid.masks):
        current = {}
        for effect, (cost, bits) in previous.items():
            out.check()
            for press in (0, 1):
                stats["transitions"] += 1
                d = effect ^ mask if press else effect
                if grid.side > 4 and (d ^ target) & ~future[i+1]:
                    stats["discarded"] += 1
                    continue
                price = cost + press
                if d not in current or price < current[d][0]:
                    current[d] = price, bits | (press << i)
        previous = current
        stats["entries"] += len(current)
        stats["peak"] = max(stats["peak"], len(current))
        price, witness = current.get(target, (None, 0))
        note = f"Layer {i+1}. {len(current)} effects. Target cost {price if price is not None else 'infinite'}."
        out.log(Event("layer", note, grid.goal if price is not None else state, depth=i+1))
    if target in previous:
        out.moves = cells(previous[target][1])
        out.status = "proven optimal"
