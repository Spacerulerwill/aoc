from typing import Any
from itertools import combinations


def puzzle(input: str) -> Any:
    grid = [list(row) for row in input.splitlines()]
    print(grid)
    trees = set()
    squares = 0
    for r, row in enumerate(grid):
        for c, col in enumerate(row):
            if col == "#":
                trees.add((r, c))
    for (r1, c1), (r2, c2) in combinations(sorted(trees), 2):
        if c2 <= c1:
            continue
        dr = r2 - r1
        dc = c2 - c1
        tree3 = (r1 + dc, c1 - dr)
        tree4 = (r2 + dc, c2 - dr)
        if tree3 in trees and tree4 in trees:
            squares += 1
    return squares
