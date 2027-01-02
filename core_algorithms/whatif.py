"""Read-only forecasts for a single decision in the Butterfly Effect game."""
from core_algorithms.dynamic import dynamic
from core_algorithms.greedy import greedy
from core_algorithms.model import Grid
from core_algorithms.records import solve


def forecast(size, state, cell):
    """Evaluate the first press separately from the policy used afterwards."""
    if type(size) is not int or not 3 <= size <= 6:
        raise ValueError("Choose a board from 3 to 6 tiles wide.")
    g = Grid(size)
    if type(state) is not int or not 0 <= state <= g.goal:
        raise ValueError("Invalid starting board.")
    if type(cell) is not int or not 0 <= cell < g.n:
        raise ValueError("Choose a tile inside the board.")
    if state == g.goal:
        return dict(status="solved")

    best = solve(dynamic, g, state)
    if best.status != "proven optimal":
        return dict(status="unreachable")
    local = solve(greedy, g, state)
    distance = len(best.moves)
    # A suffix of a shortest path is shortest. Reuse it if the picks tie.
    suffixes = {best.moves[0]: best.moves[1:]}

    def branch(first, greedy_run=False):
        if first is None:
            return dict(moves=[], boards=[state], gain=None, left=distance,
                        extra=None, outcome="stalled")
        after = g.click(state, first)
        if first not in suffixes:
            # Every press is reversible, so a solvable board remains solvable.
            suffixes[first] = solve(dynamic, g, after).moves
        left = len(suffixes[first])
        extra = 1 + left - distance
        moves = local.moves if greedy_run else [first] + suffixes[first]
        boards = [state]
        for move in moves:
            boards.append(g.click(boards[-1], move))
        outcome = ("stalled" if boards[-1] != g.goal else
                   "optimal" if len(moves) == distance else "longer")
        return dict(moves=moves, boards=boards, gain=after.bit_count()-state.bit_count(),
                    left=left, extra=extra, outcome=outcome)

    return dict(status="ready", distance=distance, branches=[
        branch(cell), branch(local.moves[0] if local.moves else None, True),
        branch(best.moves[0])])
