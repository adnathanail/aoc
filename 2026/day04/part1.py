from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=4)
inp = puzzle.input_data


def try_instrs(barcode, instrs):
    for i in range(len(barcode)):
        if barcode[i] != "?" and barcode[i] != instrs[i % len(instrs)]:
            return False
    return True


def get_only_char(barcode):
    only_char = None
    for char in barcode:
        if char != "?":
            if only_char is not None:
                return False
            only_char = char
    return only_char


def permute_instructions(partial_barcode, possible_chars):
    first, rest = partial_barcode[0], partial_barcode[1:]
    if first == "?":
        possible_firsts = possible_chars
    else:
        possible_firsts = [first]
    if not possible_firsts:
        possible_firsts = ["r"]
    if not rest:
        return possible_firsts
    out = []
    for pr in permute_instructions(rest, possible_chars):
        for pf in possible_firsts:
            out.append(pf + pr)
    return out


# print(permute_instructions("??rvi"))


def find_possible_instructions(barcode):
    for i in range(1, len(barcode) + 1):
        yield permute_instructions(barcode[:i], list(set(list(barcode)) - {"?"}))

def find_instructions(barcode):
    for instrs in find_possible_instructions(barcode):
        for instr in instrs:
            if try_instrs(barcode, instr):
                return instr


# print(find_instructions("yg??gor"))
# print(find_instructions("??bg?v??"))
# print(try_instrs("o??v???y", "ovyvo"))


tot_no_instrs = 0
for row in inp.splitlines():
    # print(row)
    instrs = "x"
    if only_char := get_only_char(row):
        instrs = only_char
    else:
        instrs = find_instructions(row)
    # print(instrs)
    if not try_instrs(row, instrs):
        print(row, instrs, try_instrs(row, instrs))
        break
    tot_no_instrs += len(instrs)

print(tot_no_instrs)