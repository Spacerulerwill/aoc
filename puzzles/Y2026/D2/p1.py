from typing import Any
from itertools import islice

values = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def dist_between(a: str, b: str) -> int:
    if a == b:
        return 6
    return (values[b] - values[a]) % 6


def puzzle(input: str) -> Any:
    input = input.strip()
    n = len(input)
    total = 0
    for i in range(n):
        if i == 0:
            last = "r"
        else:
            last = input[i - 1]
        current = input[i]
        distance = dist_between(last, current)
        total += distance
    return total
