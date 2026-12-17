from aocd.models import Puzzle
import math

puzzle = Puzzle(year=2026, day=8)
inp = puzzle.input_data
inp = """Seed: abcde
Password start: 60
Password length: 8"""

seed_str, start_str, length_str = inp.splitlines()
seed = seed_str.removeprefix("Seed: ")
start = int(start_str.removeprefix("Password start: "))
length = int(length_str.removeprefix("Password length: "))

# print(seed, start, length)

curr = seed
N = 1
while len(curr) < (start + length):
    curr += curr[N - 1 : 2 * N - 1][::-1]
    N += 1
    print(N, len(curr), curr)
    # print(N, len(curr) - len(seed), curr[len(seed):])

print(curr[start - 1 : start + length - 1])

def get_triangle_number_index(n):
    return math.floor((math.sqrt(8*n + 1) - 1) / 2)

def nth_triangle_number(n):
    # TODO check if not int
    return int((n * (n + 1)) / 2)

def get_char_at(i):
    step_no = get_triangle_number_index(i - len(seed))  # +C ?
    # print(step_no)
    smallest_length_of_seed_with_i = nth_triangle_number(step_no + 1) + len(seed)
    # print(smallest_length_of_seed_with_i)
    rev_index_for_i = smallest_length_of_seed_with_i - i - 1
    # print(rev_index_for_i)
    return curr[rev_index_for_i + step_no]

for i in range(start - 1, start + length):
# for i in [20 - 1]:
    print(i, curr[i], get_char_at(i))

# n = start + length - len(seed) + 3
# print(n)
# print((math.sqrt(8*n + 1) - 1) / 2)
# print(math.floor((math.sqrt(8*n + 1) - 1) / 2))