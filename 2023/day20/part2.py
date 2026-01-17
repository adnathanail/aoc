from math import lcm
from typing import Literal, TypedDict

from aocd.models import Puzzle

puzzle = Puzzle(year=2023, day=20)
inp = puzzle.input_data


class Module(TypedDict):
    type: Literal["flipflop", "conjunction"]
    dests: tuple[str, ...]


type Modules = dict[str, Module]


def parse_modules(module_str: str) -> tuple[Modules, tuple[str, ...]]:
    out: Modules = {}

    broadcaster_dests: tuple[str, ...] | None = None

    for row in module_str.split("\n"):
        module_details, destinations_str = row.split(" -> ")
        destinations = tuple(destinations_str.split(", "))
        if module_details == "broadcaster":
            broadcaster_dests = destinations
            continue
        elif module_details[0] == "%":
            module_type = "flipflop"
            module_name = module_details[1:]
        elif module_details[0] == "&":
            module_type = "conjunction"
            module_name = module_details[1:]
        else:
            raise Exception(f"Invalid module '{module_details}'")
        out[module_name] = {"type": module_type, "dests": destinations}

    if broadcaster_dests is None:
        raise Exception("Couldn't find broadcaster")

    return out, broadcaster_dests


def get_initial_states(modules: Modules):
    out = {}
    for mod_name, mod in modules.items():
        if mod["type"] == "flipflop":
            out[mod_name] = False
        elif mod["type"] == "conjunction":
            out[mod_name] = {
                origin: False
                for origin in modules
                if mod_name in modules[origin]["dests"]
            }
        else:
            raise Exception(f"Invalid module type '{mod['type']}'")
    return out


def press_button(modules: Modules, states, pulses: list[tuple[str, str, bool]]):
    while pulses:
        # Get next pulse
        pulse_from, pulse_to, pulse_high = pulses.pop(0)

        if pulse_to not in modules:
            continue
        pulse_module = modules[pulse_to]

        # Flip-flop pulse
        if pulse_module["type"] == "flipflop":
            if not pulse_high:
                states[pulse_to] = not states[pulse_to]
                for dest in pulse_module["dests"]:
                    pulses.append((pulse_to, dest, states[pulse_to]))
        # Conjunction pulse
        elif pulse_module["type"] == "conjunction":
            states[pulse_to][pulse_from] = pulse_high
            all_high = all(states[pulse_to].values())
            for dest in pulse_module["dests"]:
                pulses.append((pulse_to, dest, not all_high))
        # Untyped pulse
        else:
            raise Exception(f"Invalid module type '{pulse_module['type']}'")


def states_dict_to_str(modules, states) -> str:
    out = ""
    for module in modules:
        if type(states[module]) is dict:
            for m2 in modules:
                if m2 in states[module]:
                    out += "1" if states[module][m2] else "0"
        else:
            out += "1" if states[module] else "0"
    return out


def main():
    """
    The structure of the modules has 4 distinct areas, only joining together on the penultimate node
      use get_graph() to get a GraphViz representation of the graph
    Each subsection has a cycle to its state, which sends a high pulse to the penultimate node once,
      at the end of each cycle
    So my approach is, instead of sending all 4 broadcast pulses repeatedly, just send one, until the state
      cycles. Then do the same for the other 3.
    This gives us the lengths of each sections cycle, and the lowest common denominator of these numbers
      will be the number of button presses required to send 4 high pulses to the penultimate node
      which will in turn send a low pulse to rx
    """
    modules, bc_dests = parse_modules(inp)
    states = get_initial_states(modules)

    cycle_lengths = []
    for dest in bc_dests:
        seen_states = set()
        i = 0
        while True:
            press_button(modules, states, [("broadcaster", dest, False)])
            states_str = states_dict_to_str(modules, states)
            if states_str in seen_states:
                cycle_lengths.append(i)
                break
            seen_states.add(states_str)
            i += 1

    print(lcm(*cycle_lengths))


# def get_graph():
#     import networkx as nx
#     from networkx.drawing.nx_pydot import write_dot

#     modules, bc_dests = parse_modules(inp)
#     G = nx.DiGraph()
#     for dest in bc_dests:
#         G.add_edge(
#             "broadcaster",
#             (
#                 ""
#                 if dest not in modules
#                 else "&"
#                 if modules[dest]["type"] == "conjunction"
#                 else "%"
#             )
#             + dest,
#         )
#     for mod in modules:
#         for dest in modules[mod]["dests"]:
#             G.add_edge(
#                 (
#                     ""
#                     if mod not in modules
#                     else "&"
#                     if modules[mod]["type"] == "conjunction"
#                     else "%"
#                 )
#                 + mod,
#                 (
#                     ""
#                     if dest not in modules
#                     else "&"
#                     if modules[dest]["type"] == "conjunction"
#                     else "%"
#                 )
#                 + dest,
#             )
#     write_dot(G, "day_20_part_2.dot")


if __name__ == "__main__":
    main()
