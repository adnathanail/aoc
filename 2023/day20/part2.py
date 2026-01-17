from typing import Literal, TypedDict

from aocd.models import Puzzle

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


def press_button(modules: Modules, states, pulses: list[tuple[str, str, bool]]):
    num_low = 0
    num_high = 0

    while pulses:
        # Get next pulse
        pulse_from, pulse_to, pulse_high = pulses.pop(0)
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
        # print(states)

    return num_low, num_high


def main():
    modules, bc_dests = parse_modules(inp)
    states = get_initial_states(modules)

    total_low = 0
    total_high = 0
    for i in range(1000):
        low, high = press_button(
            modules, states, [("broadcaster", dest, False) for dest in bc_dests]
        )
        low += 1  # Button press
        total_low += low
        total_high += high

    print(total_low, total_high)
    print(total_low * total_high)

    # for mod in modules:
    #     print(mod, modules[mod])

    # print(bc_dests)
    # print(get_initial_states(modules))


if __name__ == "__main__":
    main()
