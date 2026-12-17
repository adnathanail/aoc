from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=8)
inp = puzzle.input_data
# inp = """Seed: abcde
# Password start: 60
# Password length: 8"""

seed_str, start_str, length_str = inp.splitlines()
seed = seed_str.removeprefix("Seed: ")
start = int(start_str.removeprefix("Password start: "))
length = int(length_str.removeprefix("Password length: "))

print(seed, start, length)

curr = seed
N = 1
while len(curr) < (start + length):
    curr += curr[N - 1:2*N - 1][::-1]
    N += 1
    print(curr)

print(curr[start - 1:start+length - 1])