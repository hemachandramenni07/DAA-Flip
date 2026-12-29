"""One menu shared by both game modes."""
from combine import divide
from dynamic import dynamic
from greedy import greedy
from search import backtrack, bounded

MENU = {"R1   Greedy": greedy, "R1   Backtracking": backtrack,
        "R1   Branch and Bound": bounded,
        "R2   Divide and Conquer": divide, "R3   Dynamic Programming": dynamic}
