from aocd.models import Puzzle
from typing import Optional

puzzle = Puzzle(year=2026, day=2)
inp: str = puzzle.input_data

PATH: str = "roygbv"

# Convert input string into list so we can mutate it
#   (pop waypoints as we use them)
wps: list[str] = list(inp)
path_length: int = 0
curr: int = 0
while wps:
    # Index of farthest waypoint type, None until one is found
    farthest_char_ind: Optional[int] = None
    # Distance to farthest waypoint type
    farthest_char_dist: int = 7  # 6 plus 1, to account for 1 being subtracted at the end of the loop

    # Stores the current guess for the farthest waypoint type
    #   initialised the the current waypoint type, as this is the furthest possible
    maybe_farthest_char_ind: int = curr
    # Loops through waypoint types, in reverse order
    while farthest_char_ind is None:
        # If the next farthest possible waypoint type is still an option in our path, then we can exit the loop
        if PATH[maybe_farthest_char_ind] in wps:
            farthest_char_ind = maybe_farthest_char_ind
        # Otherwise, try the next closest waypoint type,
        maybe_farthest_char_ind = (maybe_farthest_char_ind - 1) % 6
        #   and decrease how far away it is
        farthest_char_dist -= 1

    # Add the distance to our overall path length,
    path_length += farthest_char_dist
    #   remove the, now used, waypoint type from our remaining waypoint types
    wps.remove(PATH[farthest_char_ind])
    #   and update the current position pointer
    curr = farthest_char_ind

print(path_length)
