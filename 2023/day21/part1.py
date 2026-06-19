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


ODD_COORDS = {
    (4, 0),
    (3, 1),
    (3, 7),
    (4, 6),
    (8, 0),
    (5, 7),
    (0, 2),
    (10, 0),
    (10, 6),
    (8, 6),
    (0, 8),
    (1, 3),
    (4, 2),
    (3, 3),
    (3, 9),
    (5, 3),
    (8, 2),
    (9, 7),
    (10, 2),
    (2, 4),
    (0, 4),
    (0, 10),
    (10, 8),
    (2, 10),
    (7, 3),
    (7, 9),
    (6, 10),
    (3, 5),
    (4, 10),
    (5, 5),
    (8, 4),
    (9, 3),
    (0, 0),
    (10, 4),
    (1, 1),
    (8, 10),
    (2, 0),
    (0, 6),
    (10, 10),
    (1, 7),
    (6, 0),
    (6, 6),
}
EVEN_COORDS = {
    (3, 4),
    (4, 9),
    (5, 4),
    (3, 10),
    (5, 10),
    (0, 5),
    (10, 3),
    (1, 0),
    (10, 9),
    (7, 4),
    (7, 10),
    (3, 0),
    (4, 5),
    (5, 0),
    (3, 6),
    (9, 4),
    (9, 10),
    (0, 7),
    (10, 5),
    (0, 1),
    (2, 1),
    (2, 7),
    (7, 0),
    (6, 7),
    (7, 6),
    (4, 1),
    (4, 7),
    (3, 8),
    (9, 0),
    (8, 1),
    (5, 8),
    (0, 3),
    (0, 9),
    (10, 1),
    (10, 7),
    (1, 4),
    (1, 10),
    (7, 2),
    (6, 3),
}


def main():
    plot_coords, start_coord = get_plot_coords_and_start_coord(inp)
    current_coords = {start_coord}
    for i in range(20):
        current_coords = get_reachable_coords_next_step(plot_coords, current_coords)
        if i % 2:
            print(i, len(current_coords), plot_coords - current_coords == EVEN_COORDS)
        else:
            print(i, len(current_coords), plot_coords - current_coords == ODD_COORDS)
    print(len(current_coords))
    print(len(plot_coords))
    # print(plot_coords - current_coords)


if __name__ == "__main__":
    main()
