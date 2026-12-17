from aocd.models import Puzzle
import math

puzzle = Puzzle(year=2026, day=8)
inp = puzzle.input_data

seed_str, start_str, length_str = inp.splitlines()
seed = seed_str.removeprefix("Seed: ")
start = int(start_str.removeprefix("Password start: "))
length = int(length_str.removeprefix("Password length: "))

start += 100000000000000

def get_triangle_number_index(n):
    return math.floor((math.sqrt(8*n + 1) - 1) / 2)

def nth_triangle_number(n):
    # TODO check if not int
    return int((n * (n + 1)) / 2)

def get_char_at_indexes(i):
    step_no = get_triangle_number_index(i - len(seed))  # +C ?
    smallest_length_of_seed_with_i = nth_triangle_number(step_no + 1) + len(seed)
    rev_index_for_i = smallest_length_of_seed_with_i - i - 1
    return rev_index_for_i + step_no

char_indexes = [get_char_at_indexes(x) for x in range(start - 1, start + length - 1)]
largest_index = max(char_indexes)

curr = seed
N = 1
while len(curr) < (largest_index + 1):
    curr += curr[N - 1 : 2 * N - 1][::-1]
    N += 1

for ind in char_indexes:
    print(curr[ind], end="")
print()
