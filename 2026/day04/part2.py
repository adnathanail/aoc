from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=4)
inp = puzzle.input_data
inp = inp.replace("\n", "")


for instr_length in range(1, len(inp)):
    instrs = ""
    for i in range(instr_length):
        chars_at_i = set(inp[i + j * instr_length] for j in range(((len(inp) - i - 1) // instr_length) + 1)) - {"?"}
        if len(chars_at_i) == 0:
            instrs += "r"
        elif len(chars_at_i) == 1:
            (ch,) = chars_at_i
            instrs += ch
        else:
            instrs = ""
            break
    if instrs:
        print(len(instrs))
        break
