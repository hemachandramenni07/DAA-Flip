"""One human turn releases one click from the CPU's fixed plan."""
from model import Board


class Match:
    def __init__(self, grid, state):
        """Share immutable geometry while isolating each player's state."""
        self.human, self.cpu = Board(grid, state), Board(grid, state)
        self.goal = grid.goal
        self.plan = None

    def human_turn(self):
        """Allow consecutive clicks only after the CPU finishes or stalls."""
        return (self.plan is not None and self.plan.status != "exhausted without solution"
                and self.human.state != self.goal and
                (len(self.cpu.moves) >= len(self.plan.moves) or
                 len(self.human.moves) == len(self.cpu.moves)))

    def cpu_turn(self):
        """Let the CPU catch up or finish when the human is done."""
        return (self.plan is not None and len(self.cpu.moves) < len(self.plan.moves)
                and (self.human.state == self.goal or len(self.cpu.moves) < len(self.human.moves)))

    def outcome(self):
        """Compare completed runs by clicks, preserving ties."""
        if self.plan is None:
            return "Computing the CPU plan..."
        if self.cpu_turn():
            return "CPU turn. Use CPU step or Play."
        if self.plan.status == "exhausted without solution":
            return "Unreachable board. Choose another puzzle."
        if self.human_turn():
            if self.cpu.state == self.goal:
                return "CPU finished. Complete your board."
            if len(self.cpu.moves) == len(self.plan.moves):
                return "CPU stuck. You can still finish."
            return "Your turn. Click a cell."
        if self.cpu.state != self.goal:
            return "You win. CPU stuck."
        difference = len(self.human.moves) - len(self.cpu.moves)
        return "Tie" if difference == 0 else ("You win" if difference < 0 else "CPU wins")
