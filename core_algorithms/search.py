"""Review 1. Four policies over the same skip-first decision tree."""
from core_algorithms.records import Event


def backtrack(grid, state, out):
    """Stop at the first solution."""
    search(grid, state, out, "first")


def bounded(grid, state, out):
    """Prove a minimum by cutting branches that cannot improve it."""
    search(grid, state, out, "bound")


def exhaustive(grid, state, out):
    """Measure the full tree, even below a solved prefix."""
    search(grid, state, out, "full")


def minimum(grid, state, out):
    """Benchmark backtracking with feasibility cuts and no cost bound."""
    search(grid, state, out, "minimum")


def search(grid, state, out, policy):
    """Use a suffix union to detect dark cells we can no longer touch."""
    suffix = [0] * (grid.n + 1)
    for i in reversed(range(grid.n)):
        suffix[i] = suffix[i+1] | grid.masks[i]
    stats = out.stats
    stats.update(nodes=0, expanded=0, depth=0, backtracks=0)
    if policy != "full":
        stats.update(unreachable=0)
    if policy == "bound":
        stats.update(prunes=0)
    if policy != "first":
        stats.update(incumbent=None)
    stack = []
    best = None
    moves = []

    def visit(i, board, parent, decision):
        """Enter a node, classify it and tell the caller whether to stop."""
        nonlocal best
        out.check()
        stats["nodes"] += 1
        node = stats["nodes"]
        stats["depth"] = max(stats["depth"], i)
        dark = grid.goal ^ board
        lower = (dark.bit_count()+4)//5 if policy == "bound" else None
        event = Event("branch", f"Decide cell {i+1}. Try skip first.", board,
                      node, parent, decision, i, len(moves), lower, best)
        if not dark and (policy != "full" or i == grid.n):
            if best is None or len(moves) < best:
                best = len(moves)
                out.moves = moves.copy()
                out.path = stack + [event]
                if policy != "first":
                    stats["incumbent"] = best
                event.kind, event.note = "goal", f"Verified {best} clicks."
            else:
                event.kind, event.note = "reject", "No improvement."
        elif policy == "bound" and best is not None and len(moves)+lower >= best:
            stats["prunes"] += 1
            event.kind = "prune"
            event.note = f"{len(moves)} + {lower} >= {best}. Cannot beat best."
        elif policy != "full" and dark & ~suffix[i]:
            stats["unreachable"] += 1
            j = (dark & ~suffix[i]).bit_length()
            event.kind, event.note = "reject", f"No future mask touches dark cell {j}."
        elif i == grid.n:
            event.kind, event.note = "reject", "Out of decisions."
        out.log(event)
        if event.kind != "branch":
            return policy == "first" and event.kind == "goal"

        stats["expanded"] += 1
        stack.append(event)
        for press in (False, True):
            child = board
            if press:
                moves.append(i)
                child = grid.click(board, i)
            choice = ("press " if press else "skip ") + str(i+1)
            done = visit(i+1, child, node, choice)
            if press:
                moves.pop()  # The caller's integer board never changed.
            if done:
                stack.pop()
                return True
            stats["backtracks"] += 1
            out.log(Event("return", f"Backtrack. Undo {choice} and return to #{node}.",
                          board, node, parent, decision, i, len(moves), lower, best))
        stack.pop()
        return False

    visit(0, state, 0, "root")
    if best is not None:
        out.status = "solved" if policy == "first" else "proven optimal"
