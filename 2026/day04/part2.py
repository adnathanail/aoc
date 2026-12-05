from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=4)
inp = puzzle.input_data
inp = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
inp = "rgbrgbrgbrgbrgbrgbrg"

INSTR_LENGTH = 3

instrs = ""
for i in range(INSTR_LENGTH):
    # print([inp[i + j*3] for j in range(((len(inp) - i - 1) // INSTR_LENGTH) + 1)])
    chars_at_i = set([inp[i + j*3] for j in range(INSTR_LENGTH)])
    if len(chars_at_i) == 1:
        (ch, ) = chars_at_i
        instrs += ch
    else:
        instrs = ""
        break

print(instrs)