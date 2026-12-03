from typing import Any


def puzzle(input: str) -> Any:
    grid = [list(row) for row in input.splitlines()]
    print(grid)
    rows = len(grid)
    cols = len(grid[0])
    squares = 0
    for r, row in enumerate(grid):
        for c, col in enumerate(row):
            # we can't make a square if the we are the very right
            if c == cols - 1:
                continue
            if col == '#':
                # create the set of trees below 
                distances_of_below_trees = set(i - r for i in range(r+1, rows) if grid[i][c] == '#')
                distances_of_right_trees= set(i - c for i in range(c+1, cols) if grid[r][i] == '#')
                union = distances_of_below_trees.intersection(distances_of_right_trees)
                for dist in union:
                    if grid[r+dist][c+dist] == '#':
                        squares += 1
    return squares                
