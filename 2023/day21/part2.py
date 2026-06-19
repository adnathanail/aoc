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
type MetaCoord = tuple[Coord, Coord]


def process_input(input_str: str) -> tuple[set[Coord], Coord, int, int]:
    out = set()
    start_coord: Coord | None = None
    rows = input_str.splitlines()
    grid_height = len(rows)
    grid_width = len(rows[0])
    for y in range(grid_height):
        for x in range(grid_width):
            if rows[y][x] == ".":
                out.add((x, y))
            elif rows[y][x] == "S":
                start_coord = (x, y)
                out.add((x, y))

    if start_coord is None:
        raise Exception("Couldn't find start coord")
    return out, start_coord, grid_height, grid_width


def get_surrounding_squares(coord: Coord) -> tuple[Coord, ...]:
    return (
        (coord[0] - 1, coord[1]),
        (coord[0] + 1, coord[1]),
        (coord[0], coord[1] - 1),
        (coord[0], coord[1] + 1),
    )


def get_reachable_coords_next_step(
    plot_coords: set[Coord],
    coord_grid_tallies: dict[Coord, set[Coord]],
    grid_height: int,
    grid_width: int,
) -> dict[Coord, set[Coord]]:
    out = {}
    for coord in coord_grid_tallies:
        for next_coord in get_surrounding_squares(coord):
            if next_coord[0] < 0:
                next_coord = (next_coord[0] + grid_width, next_coord[1])
                grid_offset = (-1, 0)
            elif next_coord[0] >= grid_width:
                continue
                next_coord = (next_coord[0] - grid_width, next_coord[1])
                grid_offset = (1, 0)
            elif next_coord[1] < 0:
                next_coord = (next_coord[0], next_coord[1] + grid_height)
                grid_offset = (0, -1)
            elif next_coord[1] >= grid_height:
                next_coord = (next_coord[0], next_coord[1] - grid_height)
                grid_offset = (0, 1)
            else:
                grid_offset = (0, 0)
            if next_coord in plot_coords:
                if next_coord not in out:
                    out[next_coord] = set()
                for grid_coord in coord_grid_tallies[coord]:
                    out[next_coord].add(
                        (grid_coord[0] + grid_offset[0], grid_coord[1] + grid_offset[1])
                    )
    return out


def main():
    plot_coords, start_coord, grid_height, grid_width = process_input(inp)
    # print(plot_coords)
    # print(start_coord)
    coord_grid_tallies: dict[Coord, set[Coord]] = {(10, 4): {(0, 0)}}
    for i in range(5):
        coord_grid_tallies = get_reachable_coords_next_step(
            plot_coords, coord_grid_tallies, grid_height, grid_width
        )
    for k in coord_grid_tallies:
        print(k, coord_grid_tallies[k])
    print(sum(len(coord_grids) for coord_grids in coord_grid_tallies.values()))


if __name__ == "__main__":
    main()
