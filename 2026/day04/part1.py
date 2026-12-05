from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=4)
inp = puzzle.input_data


def try_instrs(code, instrs):
    for i in range(len(code)):
        if code[i] != "?" and code[i] != instrs[i % len(instrs)]:
            return False
    return True


def get_only_char(code):
    only_char = None
    for char in code:
        if char != "?":
            if only_char is not None:
                return False
            only_char = char
    return only_char

for row in inp.splitlines():
    instrs = "x"
    if only_char := get_only_char(row):
        instrs = only_char

    if not try_instrs(row, instrs):
        print(row, instrs, try_instrs(row, instrs))
        break
