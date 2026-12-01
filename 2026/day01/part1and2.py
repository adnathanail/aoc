from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=1)
inp = puzzle.input_data
ids = [int(x) for x in inp.split("\n")]

id_tally = {}
for idd in ids:
    if idd not in id_tally:
        id_tally[idd] = 0
    id_tally[idd] += 1

ids_inc_freq = sorted(id_tally.keys(), key=lambda x : id_tally[x])

print("Part 1:")
print(ids_inc_freq[-1] * ids_inc_freq[-2] * ids_inc_freq[-3])

print()
print("Part 2:")
print(ids_inc_freq[0] * ids_inc_freq[1] * ids_inc_freq[2])