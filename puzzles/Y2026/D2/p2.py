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
    n = len(input)
    counter = Counter(input)
    # rearrange
    last = "r"
    rearranged = []

    while len(rearranged) != n:
        next = max(counter.keys(), key=lambda x: dist_between(last, x))
        rearranged.append(next)
        counter[next] -= 1
        if counter[next] == 0:
            del counter[next]

    total = 0
    for i in range(n):
        if i == 0:
            last = "r"
        else:
            last = rearranged[i - 1]
        current = rearranged[i]
        distance = dist_between(last, current)
        total += distance
    return total
