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
    """
    Given an integer, n, returns the index of the
        largest number which is less than n
    E.g. the 6th triangle number (ignoring 0) is 21
        so get_triangle_number_index(24) returns 6
    """
    return math.floor((math.sqrt(8 * n + 1) - 1) / 2)

def nth_triangle_number(n):
    """
    Returns the nth triangle number
    1, 3, 6, 10, 15, 21, 28
    """
    return int((n * (n + 1)) / 2)

def reflect_index(i):
    """
    Given an index into the random string
        returns the index of the smaller 'reflected' index,
        with the same value
    """
    # Work out how many steps we would need to have completed in order
    #   to generate a string long enough to contain the index i,
    #   +/- 1 or 2 (off by one errors tuned by constant fiddling below!)
    # Using the fact that the length of the string grows in accordance
    #   with the triangle numbers
    step_no = get_triangle_number_index(i - len(seed))
    # Work out how longth the seed would have been at that step number
    smallest_length_of_seed_with_i = nth_triangle_number(step_no + 1) + len(seed)
    # Work out the distance from i to the end of the seed
    rev_index_for_i = smallest_length_of_seed_with_i - i - 1
    # This index (plus the step number, because we start pulling characters at N each time)
    #   will give us the 'reflected' index with the same value as the value at i
    return rev_index_for_i + step_no


# Keep reflecting the password indices until they are small enough to calculate easily
char_indexes = range(start - 1, start + length - 1)
while max(char_indexes) > 100:
    char_indexes = [reflect_index(x) for x in char_indexes]
    print(char_indexes)

# Find the largest index required to generate up to in order to find every character
largest_index = max(char_indexes)

# Generate the seed as before
curr = seed
N = 1
while len(curr) < (largest_index + 1):
    curr += curr[N - 1 : 2 * N - 1][::-1]
    N += 1

for ind in char_indexes:
    print(curr[ind], end="")
print()
