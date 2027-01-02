"""Common result, bounded trace and cancellation contract."""
from dataclasses import dataclass, field
from time import perf_counter

LIMIT = 600


@dataclass
class Event:
    kind: str
    note: str
    state: int
    node: int = 0
    parent: int = 0
    decision: str = ""
    depth: int = 0
    cost: int = 0
    bound: int | None = None
    best: int | None = None


class Cancelled(Exception):
    """Private signal used to unwind a search cleanly."""


@dataclass
class Result:
    status: str = "exhausted without solution"
    moves: list = field(default_factory=list)
    stats: dict = field(default_factory=dict)
    trace: list = field(default_factory=list)
    path: list = field(default_factory=list)
    total: int = 0
    ms: float = 0
    stop: object = None

    def check(self):
        """Poll a thread-safe cancellation flag without touching the interface."""
        if self.stop is not None and self.stop.is_set():
            raise Cancelled

    def log(self, event):
        """Count all observations but keep only a prefix for playback."""
        self.total += 1
        if self.total <= LIMIT:
            self.trace.append(event)


def solve(strategy, grid, state, stop=None):
    """Time computation only and independently replay any claimed solution."""
    result = Result(stop=stop)
    start = perf_counter()
    try:
        result.check()
        strategy(grid, state, result)
        result.check()
        if result.status in ("solved", "proven optimal"):
            for i in result.moves:
                state = grid.click(state, i)
            if state != grid.goal:
                raise AssertionError("Invalid solution")
    except Cancelled:
        result.status = "cancelled"
        result.moves.clear()
        result.path.clear()
    result.ms = (perf_counter() - start) * 1000
    return result
