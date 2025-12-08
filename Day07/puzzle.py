import sys
import time
from itertools import pairwise
from functools import reduce
import operator

filename = 'Day07/input.txt'
# filename = 'Day07/test.txt'


def print_grid(grid):
    for row in grid:
        print(" ".join(str(cell) for cell in row))

def iter_pairs(arr):
    for i in range(0, len(arr), 2):
        yield arr[i], arr[i+1]

# Part 1

start='S'
splitter='^'
beam="|"

with open(filename) as file:
    grid = [list(line) for line in file.read().splitlines()]
    rows = len(grid)
    cols = len(grid[0])

    start_idx = grid[0].index(start)
    grid[1][start_idx] = beam

    count = 0

    for r, (splitters, space) in enumerate(iter_pairs(grid[2:])):
        row = r * 2 + 2
        
        for c in range(0, cols):
            if splitters[c] == splitter and grid[row - 1][c] == beam:
                grid[row][c - 1] = beam
                grid[row][c + 1] = beam
                grid[row + 1][c - 1] = beam
                grid[row + 1][c + 1] = beam

                count += 1
            elif grid[row - 1][c] == beam:
                grid[row][c] = beam
                grid[row + 1][c] = beam

        print_grid(grid)
        print("\n------------------------------\n")
    print(count)

# Part 2

with open(filename) as file:
    gs = [list(line) for line in file.read().splitlines()]

    for r, (splitters, space) in enumerate(iter_pairs(grid[2:])):
        row = r * 2 + 2
        
        for c in range(0, cols):
            if splitters[c] == splitter and grid[row - 1][c] == beam:
                prev = gs[row - 1][c]

                topval = 1
                if prev != ".":
                    topval = prev

                if gs[row][c - 1] == '.':
                    gs[row][c - 1] = topval
                    gs[row + 1][c - 1] = topval
                else:
                    val = gs[row][c - 1]
                    gs[row][c - 1] += topval
                    gs[row + 1][c - 1] += topval

                if gs[row][c + 1] == '.':
                    gs[row][c + 1] = topval
                    gs[row + 1][c + 1] = topval
                else:
                    val = gs[row][c + 1]
                    gs[row][c + 1] += topval
                    gs[row + 1][c + 1] += topval

            elif grid[row - 1][c] == beam:
                current = gs[row][c]
                if current == '.':
                    gs[row][c] = gs[row - 1][c]
                    gs[row + 1][c] = gs[row - 1][c]
                else:
                    gs[row][c] = current + gs[row - 1][c]
                    gs[row + 1][c] = current + gs[row - 1][c]

        print_grid(gs)
        print("\n------------------------------\n")
    
    nums = [x for x in gs[-1] if x != '.']
    print(reduce(operator.add, nums))
