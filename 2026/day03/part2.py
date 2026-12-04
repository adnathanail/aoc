from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=3)
inp = puzzle.input_data
inp = """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#"""

grid = [list(s) for s in inp.splitlines()]

trees = []

for y in range(len(grid)):
    for x in range(len(grid[y])):
        if grid[y][x] == "#":
            trees.append((x, y))

def sub_tuple(tup_a, tup_b):
    return ((tup_a[0] - tup_b[0], tup_a[1] - tup_b[1]))

def rotate_tuple(tup):
    # return (tup[1], -tup[0])
    return (-tup[1], tup[0])

def add_tuple(tup_a, tup_b):
    return ((tup_a[0] + tup_b[0], tup_a[1] + tup_b[1]))

num_squares = 0
for i in range(len(trees)):
    for j in range(i + 1, len(trees)):
        if trees[i][0] > trees[j][0]:
            continue
        delta = rotate_tuple(sub_tuple(trees[j], trees[i]))
        if add_tuple(trees[i], delta) in trees and add_tuple(trees[j], delta) in trees:
            num_squares += 1
            print(trees[i], trees[j], add_tuple(trees[i], delta), add_tuple(trees[j], delta))
        # print(trees[i], trees[j], delta)
        # print(trees[i], trees[j], sub_tuple(trees[j], trees[i]), delta)

print(num_squares)