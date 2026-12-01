from collections import Counter
from dataclasses import dataclass
from heapq import heapify_max, heappop_max
from math import prod
from typing import Any


@dataclass
class IdCount:
    id: str
    count: int

    def __lt__(self, other: IdCount) -> bool:
        return self.count < other.count


def puzzle(input: str) -> Any:
    # get each id
    ids = input.splitlines()
    # count them all - O(n)
    counter = Counter(ids)
    # conver to flat list O(n)
    counts = [IdCount(id, count) for id, count in counter.items()]
    # use max heap to get top - 3 * log(n)
    top_3 = []
    heapify_max(counts)
    for _ in range(3):
        top_3.append(heappop_max(counts).id)
    return prod(int(id) for id in top_3)
