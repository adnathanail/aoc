"""Terminal visualisation of 2026 day 2 part 1.

The endless line of waypoints (roygbvroygbv...) is folded up into a closed loop that fills a
rectangle, so the walker can keep going around it forever. The queue of upcoming waypoints from
the input is shown at the top, and the walker's current position is highlighted, with a short
bright trail behind it.

The loop has to be a multiple of 6 cells long, so the colours line up where it joins back on
itself. A single Hilbert curve (or its closed cousin, the Moore curve) covers 4^n cells, and 4^n
is never a multiple of 3, so instead the loop is made of a grid of square blocks, each holding a
Hilbert curve, joined end to end in a ring. Any grid with a multiple of 6 blocks works, so the
grid is sized to fill as much of the terminal as possible.

Usage:
    python claude_vis.py [delay] [waypoints]

    delay      seconds per cell moved (default 0.03)
    waypoints  a string of waypoints to use instead of the puzzle input, e.g. "gyrbv"
"""

import shutil
import sys
import time

PATH = "roygbv"

COLOURS = {
    "r": (230, 57, 70),
    "o": (247, 140, 30),
    "y": (240, 210, 40),
    "g": (60, 190, 90),
    "b": (50, 130, 240),
    "v": (160, 80, 220),
}

RESET = "\x1b[0m"
BOLD = "\x1b[1m"
DIM = "\x1b[2m"
HIDE_CURSOR = "\x1b[?25l"
SHOW_CURSOR = "\x1b[?25h"
ALT_SCREEN_ON = "\x1b[?1049h"
ALT_SCREEN_OFF = "\x1b[?1049l"
HOME = "\x1b[H"
CLEAR_SCREEN = "\x1b[2J"

# The 8 symmetries of a square of side n, as functions of (x, y)
SYMMETRIES = [
    lambda x, y, n: (x, y),
    lambda x, y, n: (n - 1 - x, y),
    lambda x, y, n: (x, n - 1 - y),
    lambda x, y, n: (n - 1 - x, n - 1 - y),
    lambda x, y, n: (y, x),
    lambda x, y, n: (n - 1 - y, x),
    lambda x, y, n: (y, n - 1 - x),
    lambda x, y, n: (n - 1 - y, n - 1 - x),
]

# How many cells behind the walker stay bright
TRAIL_LENGTH = 12
# Brightness of cells away from the walker's trail
BASE_BRIGHTNESS = 0.4


def hilbert_point(n: int, d: int) -> tuple[int, int]:
    """The d-th cell of a Hilbert curve filling an n x n square (n a power of 2).

    The curve starts at (0, 0) and ends at (n - 1, 0).
    """
    x = y = 0
    s = 1
    while s < n:
        rx = 1 & (d // 2)
        ry = 1 & (d ^ rx)
        if ry == 0:
            if rx == 1:
                x, y = s - 1 - x, s - 1 - y
            x, y = y, x
        x += s * rx
        y += s * ry
        d //= 4
        s *= 2
    return x, y


def adjacent(a: tuple[int, int], b: tuple[int, int]) -> bool:
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1


def block_ring(cols: int, rows: int) -> list[tuple[int, int]]:
    """A cycle visiting every block of a cols x rows grid once, as (column, row) pairs.

    Needs both sides at least 2 and an even number of blocks. With an even number of rows, it
    runs along the top row, snakes back and forth through the rest of the grid leaving the first
    column free, then returns up the first column. With an odd number of rows, it does the same
    on the transposed grid.
    """
    if rows % 2:
        return [(x, y) for y, x in block_ring(rows, cols)]
    ring = [(x, 0) for x in range(cols)]
    for y in range(1, rows):
        xs = range(cols - 1, 0, -1) if y % 2 else range(1, cols)
        ring += [(x, y) for x in xs]
    ring += [(0, y) for y in range(rows - 1, 0, -1)]
    return ring


def build_loop(order: int, cols: int, rows: int) -> list[tuple[int, int]]:
    """A closed loop of cells filling a grid of cols x rows blocks, each 2^order cells square.

    Each block holds a Hilbert curve, rotated or reflected so that it starts next to where the
    previous block's curve ended. The orientations are found by backtracking.
    """
    n = 2**order
    ring = block_ring(cols, rows)
    base = [hilbert_point(n, d) for d in range(n * n)]

    def block_curve(block: tuple[int, int], sym) -> list[tuple[int, int]]:
        bx, by = block
        return [(bx * n + sx, by * n + sy) for sx, sy in (sym(x, y, n) for x, y in base)]

    def search(i: int, loop: list[tuple[int, int]]) -> list[tuple[int, int]] | None:
        if i == len(ring):
            return loop if adjacent(loop[-1], loop[0]) else None
        for sym in SYMMETRIES:
            curve = block_curve(ring[i], sym)
            if loop and not adjacent(loop[-1], curve[0]):
                continue
            found = search(i + 1, loop + curve)
            if found:
                return found
        return None

    loop = search(0, [])
    assert loop is not None
    return loop


def rgb(char: str, brightness: float = 1.0) -> tuple[int, int, int]:
    r, g, b = COLOURS[char]
    return int(r * brightness), int(g * brightness), int(b * brightness)


def fg(colour: tuple[int, int, int]) -> str:
    return "\x1b[38;2;{};{};{}m".format(*colour)


def bg(colour: tuple[int, int, int]) -> str:
    return "\x1b[48;2;{};{};{}m".format(*colour)


def highlighted(char: str) -> str:
    return f"\x1b[30m{bg(rgb(char))}{BOLD}{char}{RESET}"


def render_queue(remaining: str, width: int) -> str:
    """The upcoming waypoints, the current target highlighted, fitted to one line."""
    # Leave room for the "…" shown when the queue doesn't fit
    room = max(width - len("queue  ") - 1, 1)
    out = f"{DIM}queue{RESET}  "
    for i, c in enumerate(remaining[:room]):
        out += highlighted(c) if i == 0 else f"{fg(rgb(c))}{c}{RESET}"
    if len(remaining) > room:
        out += f"{DIM}…{RESET}"
    return out


def choose_layout(columns: int, lines: int) -> tuple[int, int, int, int]:
    """Pick (block order, cell width, block columns, block rows) for the biggest loop that fits.

    Each cell is drawn as its letter followed by a horizontal link (or gap) to its right
    neighbour, with a row of vertical links (or gaps) between rows of letters. A cell 4
    characters wide and 2 rows tall looks about square, since terminal characters are about
    twice as tall as they are wide; 3 wide is used instead if it fits more cells.

    Blocks of order 2 or more are preferred, since smaller ones don't look much like a Hilbert
    curve. Lines are kept free for the queue and a blank line above the drawing, and the path
    length below it.
    """
    best = None
    for order in range(1, 7):
        n = 2**order
        for cell_w in (4, 3):
            max_cols = ((columns - 1) // cell_w + 1) // n
            max_rows = (lines - 2) // 2 // n
            for cols in range(2, max_cols + 1):
                for rows in range(2, max_rows + 1):
                    if cols * rows % 6:
                        continue
                    score = (order >= 2, cols * rows * n * n, cell_w, order)
                    if best is None or score > best[0]:
                        best = (score, (order, cell_w, cols, rows))
    if best is None:
        sys.exit("Terminal is too small, make it at least 24 columns by 10 lines")
    return best[1]


def main() -> None:
    delay = float(sys.argv[1]) if len(sys.argv) > 1 else 0.03
    if len(sys.argv) > 2:
        inp = sys.argv[2]
    else:
        from aocd.models import Puzzle

        inp = Puzzle(year=2026, day=2).input_data
    inp = "".join(c for c in inp if c in PATH)

    term = shutil.get_terminal_size()
    order, cell_w, block_cols, block_rows = choose_layout(term.columns, term.lines)
    loop = build_loop(order, block_cols, block_rows)
    loop_len = len(loop)
    assert loop_len % 6 == 0
    index_at = {cell: i for i, cell in enumerate(loop)}
    grid_w = block_cols * 2**order
    grid_h = block_rows * 2**order
    # Width of the drawing in characters (no link after the last column)
    drawing_w = (grid_w - 1) * cell_w + 1

    def linked(a: tuple[int, int], b: tuple[int, int]) -> bool:
        """Whether cells a and b are next to each other along the loop."""
        if b not in index_at:
            return False
        return (index_at[b] - index_at[a]) % loop_len in (1, loop_len - 1)

    def link(char: str, a: tuple[int, int], b: tuple[int, int], trail: dict[int, float]) -> str:
        """A link character between cells a and b, brighter where the walker has just been."""
        if index_at[a] in trail and index_at[b] in trail:
            return f"{fg((200, 200, 200))}{char}{RESET}"
        return f"{DIM}{char}{RESET}"

    def draw(pos: int, remaining: str) -> None:
        here = pos % loop_len
        # Brightness of each cell on the trail, fading out behind the walker
        trail = {here: 1.0}
        for k in range(1, TRAIL_LENGTH + 1):
            trail[(here - k) % loop_len] = 1 - k / (TRAIL_LENGTH + 1) * (1 - BASE_BRIGHTNESS)

        out = [HOME + render_queue(remaining, drawing_w), ""]
        for y in range(grid_h):
            row = ""
            for x in range(grid_w):
                i = index_at[(x, y)]
                c = PATH[i % 6]
                if i == here:
                    row += highlighted(c)
                elif i in trail:
                    row += f"{BOLD}{fg(rgb(c, trail[i]))}{c}{RESET}"
                else:
                    row += f"{fg(rgb(c, BASE_BRIGHTNESS))}{c}{RESET}"

                right = (x + 1, y)
                if linked((x, y), right):
                    row += link("─" * (cell_w - 1), (x, y), right, trail)
                elif x + 1 < grid_w:
                    row += " " * (cell_w - 1)
            out.append(row)

            if y + 1 < grid_h:
                row = ""
                for x in range(grid_w):
                    below = (x, y + 1)
                    row += link("│", (x, y), below, trail) if linked((x, y), below) else " "
                    if x + 1 < grid_w:
                        row += " " * (cell_w - 1)
                out.append(row)

        # The path length so far, under the bottom right corner of the drawing
        length = f"path length {BOLD}{pos}{RESET}"
        out.append(" " * max(drawing_w - len(f"path length {pos}"), 0) + length)

        sys.stdout.write("\n".join(out))
        sys.stdout.flush()

    pos = 0
    path_length = 0
    finished = False
    sys.stdout.write(ALT_SCREEN_ON + HIDE_CURSOR + CLEAR_SCREEN)
    try:
        draw(pos, inp)
        time.sleep(delay * 10)

        for step, target in enumerate(inp):
            # Always move at least one cell, so a waypoint of the current type is a full lap away
            while True:
                pos += 1
                path_length += 1
                draw(pos, inp[step:])
                time.sleep(delay)
                if PATH[pos % 6] == target:
                    break
            # Brief pause on arrival
            time.sleep(delay * 3)

        draw(pos, "")
        finished = True
        time.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write(SHOW_CURSOR + ALT_SCREEN_OFF)
        sys.stdout.flush()

    if finished:
        print(f"{BOLD}Part 1:{RESET} {path_length}")
    else:
        print(f"{DIM}Stopped at path length {path_length}{RESET}")


if __name__ == "__main__":
    main()
