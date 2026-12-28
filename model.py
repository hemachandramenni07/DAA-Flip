"""Crosses boards. Bit zero is the top left, even in slash-formatted text."""
from random import Random

DEMOS = {
    "Greedy trap": "100/011/011",
    "Centre click": "101/000/101",
    "All light": "111/111/111",
    "Many solutions": "0011/0111/0111/0011",
    "Unreachable": "0111/1111/1111/1111",
}


class Grid:
    def __init__(self, side):
        """Build the cell graph and one integer mask per vertex."""
        if side not in range(3, 7):
            raise ValueError("Choose a square from 3 x 3 to 6 x 6.")
        self.side = side
        self.n = side * side
        self.goal = (1 << self.n) - 1
        self.adj = []
        self.masks = []
        for i in range(self.n):
            r, c = divmod(i, side)
            near = [y * side + x for y, x in
                    ((r-1, c), (r+1, c), (r, c-1), (r, c+1))
                    if 0 <= y < side and 0 <= x < side]
            self.adj.append(near)
            self.masks.append(sum(1 << j for j in [i] + near))

    def show(self, state):
        """Format in screen order, reading the low bit first."""
        bits = f"{state:0{self.n}b}"[::-1]
        return "/".join(bits[j:j+self.side] for j in range(0, self.n, self.side))

    def click(self, state, i):
        """Follow one reversible state edge without modifying the input."""
        if not 0 <= i < self.n:
            raise IndexError(i)
        return state ^ self.masks[i]

    def generate(self, seed):
        """Scramble legally and break a possible return to the goal."""
        rng = Random(seed)
        state = self.goal
        for _ in range(self.n):
            state = self.click(state, rng.randrange(self.n))
        return state if state != self.goal else self.click(state, 0)


def parse(text):
    """Validate an editor entry and return its grid and state."""
    rows = text.strip().split("/")
    grid = Grid(len(rows))
    if any(len(row) != grid.side or set(row) - set("01") for row in rows):
        raise ValueError("Enter square rows of 0 and 1 separated by /.")
    return grid, int("".join(rows)[::-1], 2)


def cells(bits):
    """List zero-based positions in an integer set."""
    return [i for i in range(bits.bit_length()) if bits & (1 << i)]


def labels(indices):
    """Use human numbering in all visible move lists."""
    return " ".join(str(i+1) for i in indices) or "none"


class Board:
    def __init__(self, grid, state):
        """Give each player independent history stacks."""
        self.grid, self.state = grid, state
        self.moves, self.future = [], []

    def play(self, i):
        """Count one click and abandon any redo branch."""
        self.state = self.grid.click(self.state, i)
        self.moves.append(i)
        self.future.clear()

    def history(self, redo=False):
        """Transfer the last move across stacks and reverse or repeat it."""
        source, target = (self.future, self.moves) if redo else (self.moves, self.future)
        if source:
            i = source.pop()
            target.append(i)
            self.state = self.grid.click(self.state, i)
            return i
