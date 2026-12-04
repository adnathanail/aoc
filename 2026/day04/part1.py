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


def find_instructions(code, ind=0, instrs=None):
    # Set instructions to first characer of code by default
    if instrs is None:
        instrs = (code[0], )
    # Stop once we have checked every character in the code
    if ind >= len(code):
        return instrs
    # If our instructions don't match the code, retreat
    if code[ind] != instrs[ind % len(instrs)]:
        return False
    # If we find a work set of instructions, return them
    if working_instrs := find_instructions(code, ind + 1, instrs):
        return working_instrs
    # Otherwise, try adding another character
    return find_instructions(code, ind + 1, instrs + (code[ind + 1], ))

print(find_instructions("rgbrgb"))