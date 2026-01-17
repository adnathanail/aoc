from math import prod

from aocd.models import Puzzle

puzzle = Puzzle(year=2023, day=19)
inp = puzzle.input_data


type WorkflowRule = tuple[str, str, int, str] | str
type Workflows = dict[str, list[WorkflowRule]]


def get_workflows(inp: str) -> Workflows:
    workflow_str = inp.split("\n\n")[0]

    workflows: Workflows = {}

    for wf in workflow_str.split("\n"):
        wf_name, rest = wf.split("{")
        rest = rest[:-1]

        rules = []
        for rule in rest.split(","):
            if ":" in rule:
                rest, after_rule = rule.split(":")
                rules.append((rest[0], rest[1], int(rest[2:]), after_rule))
            else:
                rules.append(rule)
        workflows[wf_name] = rules

    return workflows


def get_num_valid_ranges(
    workflows: Workflows, wf_name: str, ranges: dict[str, tuple[int, int]]
):
    if wf_name == "A":
        return prod([(r[1] - r[0] + 1) for r in ranges.values()])
    elif wf_name == "R":
        return 0

    out = 0
    wf = workflows[wf_name]
    for rule in wf:
        if type(rule) is tuple:
            rule_category, rule_comparator, rule_threshold, rule_next_rule = rule
            if rule_comparator == "<":
                accepted_range = (ranges[rule_category][0], rule_threshold - 1)
                non_accepted_range = (rule_threshold, ranges[rule_category][1])
            elif rule_comparator == ">":
                accepted_range = (rule_threshold + 1, ranges[rule_category][1])
                non_accepted_range = (ranges[rule_category][0], rule_threshold)
            else:
                raise Exception(f"Invalid comparator {rule_comparator}")

            accepted_ranges = {
                k: (accepted_range if k == rule_category else v)
                for k, v in ranges.items()
            }
            out += get_num_valid_ranges(workflows, rule_next_rule, accepted_ranges)
            ranges = {
                k: (non_accepted_range if k == rule_category else v)
                for k, v in ranges.items()
            }
        if type(rule) is str:
            out += get_num_valid_ranges(workflows, rule, ranges)

    return out


wfs = get_workflows(inp)

print(
    get_num_valid_ranges(
        wfs, "in", {"x": (1, 4000), "m": (1, 4000), "a": (1, 4000), "s": (1, 4000)}
    )
)
