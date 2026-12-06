from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=3)
inp = puzzle.input_data

grid = [list(s) for s in inp.splitlines()]

num_squares = 0
for y in range(len(grid)):
    for x in range(len(grid[y])):
        if grid[y][x] == ".":
            continue

        for x2 in range(x + 1, len(grid[y])):
            if grid[y][x2] == ".":
                continue

            y2 = y + (x2 - x)
            if y2 >= len(grid):
                continue

            if grid[y2][x] == "#" and grid[y2][x2] == "#":
                num_squares += 1

print(num_squares)
