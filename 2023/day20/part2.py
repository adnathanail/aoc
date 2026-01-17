from collections import deque
from typing import Literal, TypedDict

import networkx as nx
import numpy as np
from aocd.models import Puzzle
from networkx.drawing.nx_pydot import write_dot

puzzle = Puzzle(year=2023, day=20)
inp = puzzle.input_data

# inp = """broadcaster -> a, b, c
# %a -> b
# %b -> c
# %c -> inv
# &inv -> a"""

# inp = """broadcaster -> a
# %a -> inv, con
# &inv -> b
# %b -> con
# &con -> output"""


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


class RXGotTheMessage(Exception):
    pass


def press_button(
    modules: Modules, states, pulses, initial_pulses: list[tuple[str, str, bool]]
):
    num_low = 0
    num_high = 0

    for i in range(len(initial_pulses)):
        pulses[i] = initial_pulses[i]
    pulses_left = 0
    pulses_right = len(initial_pulses)

    while pulses_left != pulses_right:
        # Get next pulse
        pulse_from, pulse_to, pulse_high = pulses[pulses_left]
        pulses_left += 1
        # print(pulse_from, pulse_to, pulse_high)

        if pulse_high:
            num_high += 1
        else:
            num_low += 1

        if pulse_to not in modules:
            if pulse_to == "rx" and not pulse_high:
                raise RXGotTheMessage()
            # print(f"\tPulse {pulse_high} to {pulse_to}")
            continue
        pulse_module = modules[pulse_to]

        # Flip-flop pulse
        if pulse_module["type"] == "flipflop":
            if not pulse_high:
                states[pulse_to] = not states[pulse_to]
                for dest in pulse_module["dests"]:
                    pulses[pulses_right] = (pulse_to, dest, states[pulse_to])
                    pulses_right += 1
        # Conjunction pulse
        elif pulse_module["type"] == "conjunction":
            states[pulse_to][pulse_from] = pulse_high
            all_high = all(states[pulse_to].values())
            for dest in pulse_module["dests"]:
                pulses[pulses_right] = (pulse_to, dest, not all_high)
                pulses_right += 1
        # Untyped pulse
        else:
            raise Exception(f"Invalid module type '{pulse_module['type']}'")
        # print(states)

    return num_low, num_high


def test_states():
    modules, bc_dests = parse_modules(inp)
    states = get_initial_states(modules)
    pulses = np.empty(1000, dtype=tuple)
    totl, toth = 0, 0
    for i in range(1000):
        l, h = press_button(
            modules, states, pulses, [("broadcaster", dest, False) for dest in bc_dests]
        )
        # print(l, h)
        l += 1
        totl += l
        toth += h
    print(totl * toth)
    assert states == {
        "kl": {"ff": True},
        "vd": True,
        "dx": True,
        "jj": True,
        "ld": False,
        "bn": True,
        "mv": True,
        "mx": False,
        "qm": True,
        "zd": False,
        "tq": True,
        "vm": {"th": True},
        "qr": True,
        "bv": False,
        "rf": False,
        "rk": True,
        "tj": {
            "qm": True,
            "rf": False,
            "dg": True,
            "lp": False,
            "lq": False,
            "js": False,
            "kc": True,
        },
        "dg": True,
        "xt": True,
        "fq": False,
        "gz": True,
        "rl": False,
        "rc": True,
        "km": True,
        "gv": False,
        "lr": False,
        "lg": True,
        "jh": False,
        "rs": False,
        "bt": True,
        "mf": False,
        "xf": True,
        "tp": False,
        "ch": False,
        "xp": True,
        "xh": True,
        "fz": True,
        "zp": True,
        "kv": {"hb": True},
        "ll": {"kl": False, "vm": False, "kv": False, "vb": False},
        "zz": False,
        "lp": False,
        "vb": {"tj": True},
        "th": {
            "jj": True,
            "bv": False,
            "rk": True,
            "xt": True,
            "rc": True,
            "jh": False,
            "mf": False,
            "st": False,
            "fn": False,
        },
        "sq": True,
        "st": False,
        "fx": False,
        "fj": False,
        "lq": False,
        "fn": False,
        "ct": False,
        "ff": {
            "vd": True,
            "ld": False,
            "bn": True,
            "fq": False,
            "rs": False,
            "zz": False,
            "sq": True,
            "mb": True,
        },
        "js": False,
        "mb": True,
        "hb": {
            "dx": True,
            "mv": True,
            "rl": False,
            "km": True,
            "tp": False,
            "ch": False,
            "xp": True,
            "fz": True,
            "fx": False,
        },
        "kc": True,
        "sv": False,
    }


# def main():
#     modules, bc_dests = parse_modules(inp)
#     states = get_initial_states(modules)

#     curr = False
#     prev_i = 0
#     for i in range(10000000):
#         press_button(
#             modules, states, [("broadcaster", dest, False) for dest in bc_dests]
#         )
#         # qm, rf, dg, lp, lq, js, kc
#         # if states["tj"]["qm"] != curr:
#         #     curr = states["tj"]["kc"]
#         #     print(prev_i, i, i - prev_i, curr)
#         #     prev_i = i
#         if not states["vb"]["tj"]:
#             print(i)
#         # if True in states["tj"].values():
#         #     print(i, states["tj"])
#         # print(states["lq"])

#     # print(total_low, total_high)
#     # print(total_low * total_high)

#     # for mod in modules:
#     #     print(mod, modules[mod])

#     # print(bc_dests)
#     # print(get_initial_states(modules))


if __name__ == "__main__":
    # main()

    test_states()

    # modules, bc_dests = parse_modules(inp)
    # G = nx.DiGraph()
    # for dest in bc_dests:
    #     G.add_edge(
    #         "broadcaster",
    #         (
    #             ""
    #             if dest not in modules
    #             else "&"
    #             if modules[dest]["type"] == "conjunction"
    #             else "%"
    #         ) + dest,
    #     )
    # for mod in modules:
    #     for dest in modules[mod]["dests"]:
    #         G.add_edge(
    #             (
    #                 ""
    #                 if mod not in modules
    #                 else "&"
    #                 if modules[mod]["type"] == "conjunction"
    #                 else "%"
    #             ) + mod,
    #             (
    #                 ""
    #                 if dest not in modules
    #                 else "&"
    #                 if modules[dest]["type"] == "conjunction"
    #                 else "%"
    #             ) + dest,
    #         )
    # write_dot(G, "path.dot")
