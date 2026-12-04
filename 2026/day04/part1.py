from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=4)
inp = puzzle.input_data

def try_instrs(code, instrs):
    num_full_loops = len(code) % len(instrs)
    return (instrs * (num_full_loops + 1)).startswith(code)

curr_code = "rgbrgbrg"

for i in range(1, len(curr_code)):
    if try_instrs(curr_code, curr_code[:i]):
        print(curr_code[:i])
        break
