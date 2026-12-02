"""Terminal visualisation of 2026 day 2 part 1.

Draws an endless line of waypoints (roygbvroygbv...), each in its own colour, with a ^
underneath the current position. The ^ walks forward to the next waypoint of each type
in the input, the view scrolls along with it, and the waypoints stopped at are marked
with a dot.

Usage:
    python claude_vis.py [delay] [waypoints]

    delay      seconds per character moved (default 0.03)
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
CLEAR_LINE = "\x1b[2K"

# Lines drawn per frame, so the next frame can move the cursor back up over them
FRAME_HEIGHT = 5


def fg(char: str) -> str:
    r, g, b = COLOURS[char]
    return f"\x1b[38;2;{r};{g};{b}m"


def bg(char: str) -> str:
    r, g, b = COLOURS[char]
    return f"\x1b[48;2;{r};{g};{b}m"


def coloured(char: str, extra: str = "") -> str:
    return f"{extra}{fg(char)}{char}{RESET}"


def draw(
    pos: int,
    view_start: int,
    width: int,
    stops: set[int],
    target: str | None,
    step: int,
    total: int,
    path_length: int,
    remaining: str,
    first_frame: bool,
) -> None:
    out = []
    if not first_frame:
        out.append(f"\x1b[{FRAME_HEIGHT}A")

    # Status line
    target_str = coloured(target, BOLD) if target else f"{DIM}done{RESET}"
    status = (
        f"{BOLD}step{RESET} {step}/{total}   "
        f"{BOLD}heading for{RESET} {target_str}   "
        f"{BOLD}path length{RESET} {path_length}"
    )
    out.append(CLEAR_LINE + status)

    # Upcoming waypoints from the input, the current target highlighted
    queue_width = max(width - 8, 1)
    upcoming = remaining[:queue_width]
    queue = ""
    for i, c in enumerate(upcoming):
        queue += f"\x1b[30m{bg(c)}{BOLD}{c}{RESET}" if i == 0 else coloured(c)
    if len(remaining) > queue_width:
        queue += f"{DIM}…{RESET}"
    out.append(CLEAR_LINE + f"{DIM}queue{RESET}  {queue}")

    out.append(CLEAR_LINE)

    # The waypoint line, with the one under the ^ in bold on its own colour
    line = ""
    for p in range(view_start, view_start + width):
        c = PATH[p % 6]
        if p == pos:
            line += f"\x1b[30m{bg(c)}{BOLD}{c}{RESET}"
        else:
            line += coloured(c)
    out.append(CLEAR_LINE + line)

    # The ^ under the current position, and dots under every waypoint stopped at
    marker = ""
    for p in range(view_start, view_start + width):
        if p == pos:
            marker += f"{BOLD}^{RESET}"
        elif p in stops:
            marker += f"{fg(PATH[p % 6])}·{RESET}"
        else:
            marker += " "
    out.append(CLEAR_LINE + marker)

    sys.stdout.write("\n".join(out) + "\n")
    sys.stdout.flush()


def main() -> None:
    delay = float(sys.argv[1]) if len(sys.argv) > 1 else 0.03
    if len(sys.argv) > 2:
        inp = sys.argv[2]
    else:
        from aocd.models import Puzzle

        inp = Puzzle(year=2026, day=2).input_data
    inp = "".join(c for c in inp if c in PATH)

    width = max(shutil.get_terminal_size().columns, 20)
    # Scroll the view once the ^ gets this far across, keeping some of the road ahead visible
    scroll_at = width * 2 // 3

    pos = 0
    view_start = 0
    path_length = 0
    stops: set[int] = set()

    sys.stdout.write(HIDE_CURSOR)
    try:
        draw(pos, view_start, width, stops, inp[0] if inp else None, 0, len(inp), 0, inp, True)
        time.sleep(delay * 10)

        for step, target in enumerate(inp):
            # Always move at least one step, so a waypoint of the current type is a full lap away
            pos += 1
            path_length += 1
            while True:
                if pos - view_start > scroll_at:
                    view_start = pos - scroll_at
                draw(pos, view_start, width, stops, target, step, len(inp), path_length, inp[step:], False)
                time.sleep(delay)
                if PATH[pos % 6] == target:
                    break
                pos += 1
                path_length += 1

            stops.add(pos)
            # Brief pause on arrival
            time.sleep(delay * 3)

        draw(pos, view_start, width, stops, None, len(inp), len(inp), path_length, "", False)
        print(f"\n{BOLD}Part 1:{RESET} {path_length}")
    except KeyboardInterrupt:
        print(f"\n{DIM}stopped at path length {path_length}{RESET}")
    finally:
        sys.stdout.write(SHOW_CURSOR)
        sys.stdout.flush()


if __name__ == "__main__":
    main()
