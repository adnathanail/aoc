from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=7)
inp = puzzle.input_data
# inp = puzzle.examples[0].input_data

locations = {}
for row in inp.splitlines():
    label, location = row.split(" is ")
    locations[label] = location

SPACES = "  "

def get_location(lab, ind=0):
    if locations[lab].startswith("between"):
        from_lab, to_lab = locations[lab][8:].split(" and ")
        print(SPACES * ind, lab, "bet", from_lab, to_lab)
        from_loc = get_location(from_lab, ind + 1)
        to_loc = get_location(to_lab, ind + 1)
        out = ((from_loc[0] + to_loc[0])/2, (from_loc[1] + to_loc[1])/2)
        print(SPACES * ind, "=", out)
    elif locations[lab].startswith("at"):
        x_str, y_str = locations[lab][3:].split(",")
        out = (int(x_str), int(y_str))
        print(SPACES * ind, lab, "at", x_str, y_str, "=", out)
    else:
        delta_str, delt_lab = locations[lab].split(" from ")
        delta_x_str, delta_y_str = delta_str.split(",")
        delta = (int(delta_x_str), int(delta_y_str))
        print(SPACES * ind, lab, "delt", delta)
        delt_loc = get_location(delt_lab, ind + 1)
        out = (delta[0] + delt_loc[0], delta[1] + delt_loc[1])
        print(SPACES * ind, "=", out)
    return out

print(get_location("SHOVEL"))
# 17517, 15487
# 17517,15487