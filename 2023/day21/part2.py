from aocd.models import Puzzle

puzzle = Puzzle(year=2023, day=21)
inp = puzzle.input_data
inp = """...........
.....###.#.
.###.##..#.
..#.#...#..
....#.#....
.##..S####.
.##..#...#.
.......##..
.##.#.####.
.##..##.##.
..........."""

type Coord = tuple[int, int]


def get_plot_coords_and_start_coord(input_str: str) -> tuple[set[Coord], Coord]:
    out = set()
    start_coord: Coord | None = None
    rows = input_str.splitlines()
    for y in range(len(rows)):
        for x in range(len(rows[y])):
            if rows[y][x] == ".":
                out.add((x, y))
            elif rows[y][x] == "S":
                start_coord = (x, y)
                out.add((x, y))

    if start_coord is None:
        raise Exception("Couldn't find start coord")
    return out, start_coord


def get_surrounding_squares(coord: Coord) -> tuple[Coord, ...]:
    return (
        (coord[0] - 1, coord[1]),
        (coord[0] + 1, coord[1]),
        (coord[0], coord[1] - 1),
        (coord[0], coord[1] + 1),
    )


def get_reachable_coords_next_step(
    plot_coords: set[Coord], current_coords: set[Coord]
) -> set[Coord]:
    out = set()
    for curr_coord in current_coords:
        for next_coord in get_surrounding_squares(curr_coord):
            if next_coord in plot_coords:
                out.add(next_coord)
    return out


def main():
    plot_coords, start_coord = get_plot_coords_and_start_coord(inp)
    # print(plot_coords)
    # print(start_coord)
    current_coords = {start_coord}
    for i in range(64):
        current_coords = get_reachable_coords_next_step(plot_coords, current_coords)
    print(len(current_coords))


if __name__ == "__main__":
    main()
