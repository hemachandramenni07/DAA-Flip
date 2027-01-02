"""Review 2. Enumerate full-board XOR effects of one set of decisions."""


def partials(grid, order, other, target, out):
    """Emit (effect, cost, press bits). Keep every potentially useful half."""
    future = [0] * (len(order)+1)
    for i in other:
        future[-1] |= grid.masks[i]
    for k in reversed(range(len(order))):
        future[k] = future[k+1] | grid.masks[order[k]]

    def visit(k, effect, chosen):
        """Cut only if even the opposite half cannot repair a mismatched bit."""
        out.check()
        out.stats["half nodes"] += 1
        if grid.side > 4 and (effect ^ target) & ~future[k]:
            out.stats["half cuts"] += 1
            return
        if k == len(order):
            yield effect, chosen.bit_count(), chosen
            return
        i = order[k]
        yield from visit(k+1, effect, chosen)
        yield from visit(k+1, effect ^ grid.masks[i], chosen | (1 << i))

    yield from visit(0, 0, 0)
