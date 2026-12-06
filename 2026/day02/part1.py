from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=2)
inp = puzzle.input_data

PATH = "roygbv"

path_length = 0
curr = 0
for char in inp:
    nxt = PATH.index(char)
    dist = (nxt - curr) % 6
    if dist == 0:
        dist = 6
    path_length += dist
    curr = nxt

print(path_length)
