from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=4)
inp = puzzle.input_data


def try_instrs(barcode, instrs):
    """
    Given a barcode and some instructions,
        returns whether the instructions correctly print the barcode
    """
    for i in range(len(barcode)):
        if barcode[i] != "?" and barcode[i] != instrs[i % len(instrs)]:
            return False
    return True


def get_only_char(barcode):
    """
    Given a barcode,
        if there is only one specific char (i.e. non-? char), returns it
        if there is more than one, returns False
        if there are no specific chars(i.e. all ?), returns None
    """
    only_char = None
    for char in barcode:
        if char != "?":
            if only_char is not None:
                return False
            only_char = char
    return only_char


def permute_instructions(partial_barcode, possible_chars):
    """
    Given a barcode, and all the possible characters in the barcode,
        returns all the possible combinations of barcodes it could be
    """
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


def find_possible_instructions(barcode):
    """
    Given a barcode, slices it in increasing length, and returns all the possible
        combinations of that barcode, replacing ? with the possible chars
    """
    for i in range(1, len(barcode) + 1):
        yield permute_instructions(barcode[:i], list(set(list(barcode)) - {"?"}))


def find_instructions(barcode):
    """
    Given a barcode, goes through all the possible instructions,
        and finds the one which works
    """
    for instrs in find_possible_instructions(barcode):
        for instr in instrs:
            if try_instrs(barcode, instr):
                return instr


tot_no_instrs = 0
for row in inp.splitlines():
    # If there is only one character, that must be the instruction
    only_char = get_only_char(row)
    if only_char is None:
        instrs = "r"
    elif only_char is not False:
        instrs = only_char
    else:
        # Otherwise, brute-force all the perms
        instrs = find_instructions(row)

    # Check the instructions work
    if try_instrs(row, instrs):
        # Count the num of chars
        tot_no_instrs += len(instrs)
    else:
        print(row, instrs, try_instrs(row, instrs))

print(tot_no_instrs)
