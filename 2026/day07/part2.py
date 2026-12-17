from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=7)
inp = puzzle.input_data

locations_by_label = {}
labels_by_location = {}
for row in inp.splitlines():
    label, location = row.split(" is ")
    if label not in locations_by_label:
        locations_by_label[label] = []
    locations_by_label[label].append(location)

    if location not in labels_by_location:
        labels_by_location[location] = []
    labels_by_location[location].append(label)

for location in labels_by_location:
    # Labels with one location continue as normal
    if len(labels_by_location[location]) == 1:
        continue

    # We never have more than two labels for the same location
    if len(labels_by_location[location]) > 2:
        print("ERROR", location, labels_by_location[location])
        break

    # Add links in each direction to the two labels at the same location
    first, second = labels_by_location[location]
    locations_by_label[first].append(f"0,0 from {second}")
    locations_by_label[second].append(f"0,0 from {first}")


def parse_location_with_from(loc_from):
    delta_str, delt_lab = loc_from.split(" from ")
    delta_x_str, delta_y_str = delta_str.split(",")
    return ((int(delta_x_str), int(delta_y_str)), delt_lab)


for row in inp.splitlines():
    label, location = row.split(" is ")
    if "from" in location:
        loc_delta, loc_lab = parse_location_with_from(location)
        inv_delta = (-loc_delta[0], -loc_delta[1])
        inv_delta_str = f"{"+" if inv_delta[0] > 0 else ""}{inv_delta[0]},{"+" if inv_delta[1] > 0 else ""}{inv_delta[1]}"
        # print(label, location, parse_location_with_from(location))
        # print(f"{loc_lab} is {inv_delta_str} from {label}")
        if loc_lab not in locations_by_label:
            locations_by_label[loc_lab] = []
        locations_by_label[loc_lab].append(f"{inv_delta_str} from {label}")


def get_location(lab, visited=()):
    # Label has no location
    if lab not in locations_by_label:
        return None
    # Label already visited in this branch of the exploration
    if lab in visited:
        return None
    # Go through each location string for this label
    for location in locations_by_label[lab]:
        print(lab, "   ==   ", location)
        if location.startswith("between"):
            from_lab, to_lab = location[8:].split(" and ")
            from_loc = get_location(from_lab, visited + (lab,))
            to_loc = get_location(to_lab, visited + (lab,))
            if from_loc is None or to_loc is None:
                continue
            return ((from_loc[0] + to_loc[0]) / 2, (from_loc[1] + to_loc[1]) / 2)
        elif location.startswith("at"):
            x_str, y_str = location[3:].split(",")
            return (int(x_str), int(y_str))
        else:
            delta, delt_lab = parse_location_with_from(location)
            delt_loc = get_location(delt_lab, visited + (lab,))
            if delt_loc is None:
                continue
            return (delta[0] + delt_loc[0], delta[1] + delt_loc[1])


# print(locations_by_label["X"])
# # print(locations_by_label["RQV"])
print(get_location("X"))
