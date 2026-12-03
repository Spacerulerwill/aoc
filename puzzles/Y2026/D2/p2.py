from typing import Any
from itertools import islice
from collections import Counter

values = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def dist_between(a: str, b: str) -> int:
    if a == b:
        return 6
    return (values[b] - values[a]) % 6


def puzzle(input: str) -> Any:
    input = input.strip()
    counter = Counter(input)
    total = counter["r"] * 6
    del counter["r"]
    prev = "r"
    for _ in range(len(counter)):
        next = max(counter.keys(), key=lambda x: dist_between(prev, x))
        total += dist_between(prev, next) + 6 * (counter[next] - 1)
        del counter[next]
        prev = next
    return total
