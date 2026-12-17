from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=7)
inp = puzzle.input_data

locations = {}
for row in inp.splitlines():
    label, location = row.split(" is ")
    locations[label] = location


def get_location(lab):
    if locations[lab].startswith("between"):
        from_lab, to_lab = locations[lab][8:].split(" and ")
        from_loc = get_location(from_lab)
        to_loc = get_location(to_lab)
        return ((from_loc[0] + to_loc[0]) / 2, (from_loc[1] + to_loc[1]) / 2)
    elif locations[lab].startswith("at"):
        x_str, y_str = locations[lab][3:].split(",")
        return (int(x_str), int(y_str))
    else:
        delta_str, delt_lab = locations[lab].split(" from ")
        delta_x_str, delta_y_str = delta_str.split(",")
        delta = (int(delta_x_str), int(delta_y_str))
        delt_loc = get_location(delt_lab)
        return (delta[0] + delt_loc[0], delta[1] + delt_loc[1])


shov_loc = get_location("SHOVEL")
print(f"{int(shov_loc[0])},{int(shov_loc[1])}")
