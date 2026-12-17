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

    # If we have multiple labels for the same location
    # Combine all the locations into a set
    combined_locations = set()
    for label in labels_by_location[location]:
        combined_locations = combined_locations.union(locations_by_label[label])
    # Give all the locations to all of the labels
    for label in labels_by_location[location]:
        locations_by_label[label] = list(combined_locations)

def get_location(lab):
    # print(lab)
    if lab not in locations_by_label:
        return None
    for location in locations_by_label[lab]:
        print(lab, "   ==   ", location)
        if location.startswith("between"):
            from_lab, to_lab = location[8:].split(" and ")
            from_loc = get_location(from_lab)
            to_loc = get_location(to_lab)
            if from_loc is None or to_loc is None:
                continue
            return ((from_loc[0] + to_loc[0])/2, (from_loc[1] + to_loc[1])/2)
        elif location.startswith("at"):
            x_str, y_str = location[3:].split(",")
            return (int(x_str), int(y_str))
        else:
            delta_str, delt_lab = location.split(" from ")
            delta_x_str, delta_y_str = delta_str.split(",")
            delta = (int(delta_x_str), int(delta_y_str))
            delt_loc = get_location(delt_lab)
            if delt_loc is None:
                continue
            return (delta[0] + delt_loc[0], delta[1] + delt_loc[1])

# print(locations_by_label["X"])
print(get_location("X"))