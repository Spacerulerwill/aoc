from typing import Any
from itertools import combinations
import math


def puzzle(input: str) -> Any:
    grid = [list(row) for row in input.splitlines()]
    trees = set()
    squares = 0
    for r, row in enumerate(grid):
        for c, col in enumerate(row):
            if col == "#":
                trees.add((r, c))
    for tree1, tree2 in combinations(trees, 2):
        if tree1 == tree2:
            continue
        y_equal = tree1[1] == tree2[1]
        if not y_equal:
            continue
        dx = tree1[0] - tree2[0]
        dy = tree1[1] - tree2[1]
        distance_between = math.ceil(math.sqrt(dx * dx + dy * dy))
        tree3 = (tree1[0], tree1[1] + distance_between)
        tree4 = (tree2[0], tree2[1] + distance_between)
        if tree3 in trees and tree4 in trees:
            squares += 1
    return squares
