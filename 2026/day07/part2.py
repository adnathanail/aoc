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

    # If we have two labels for the same location
    first,second = labels_by_location[location]
    # If both labels have the same singular location, continue as normal
    if len(locations_by_label[first]) == 1 and locations_by_label[first] == locations_by_label[second]:
        continue
    print(len(locations_by_label[first]) + len(locations_by_label[second]), locations_by_label[first], locations_by_label[second])