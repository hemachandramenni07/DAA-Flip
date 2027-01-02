"""Review 1. Strict improvement with reproducible tie breaking."""
from core_algorithms.records import Event


def gains(grid, state):
    """Return the change in lit count for each legal click."""
    lit = state.bit_count()
    return [grid.click(state, i).bit_count() - lit for i in range(grid.n)]


def greedy(grid, state, out):
    """Keep only improving clicks, including a useful prefix on a stall."""
    out.stats["candidates"] = 0
    while state != grid.goal:
        out.check()
        scores = gains(grid, state)
        out.stats["candidates"] += grid.n
        gain = max(scores)
        i = scores.index(gain)
        table = "  ".join(f"{j+1}:{v:+}" for j, v in enumerate(scores))
        if gain <= 0:
            out.status = "stuck"
            out.log(Event("stall", "No positive gain.  " + table, state))
            return
        state = grid.click(state, i)
        out.moves.append(i)
        note = f"Press {i+1}. First maximum (+{gain}).  " + table
        out.log(Event("gain", note, state, cost=len(out.moves)))
    out.status = "solved"
