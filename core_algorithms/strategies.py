"""One menu shared by all four game modes."""
from core_algorithms.combine import divide
from core_algorithms.dynamic import dynamic
from core_algorithms.greedy import greedy
from core_algorithms.search import backtrack, bounded

MENU = {"R1   Greedy": greedy, "R1   Backtracking": backtrack,
        "R1   Branch and Bound": bounded,
        "R2   Divide and Conquer": divide, "R3   Dynamic Programming": dynamic}
