from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=5)
inp = puzzle.input_data


def append(A):
    return lambda curr: curr * 10 + A


def mult(A):
    return lambda curr: curr * A


def div(A):
    return lambda curr: curr // A


def rpl(A, B):
    return lambda curr: int(str(curr).replace(A, B))


def octt():
    return lambda curr: int(oct(curr)[2:])


def bksp():
    return lambda curr: curr // 10


buts = []
for bs in inp[1:-1].split("] ["):
    if bs == "bksp":
        buts.append(bksp())
    elif bs == "oct":
        buts.append(octt())
    elif "->" in bs:
        a, b = bs.split("->")
        buts.append(rpl(a, b))
    elif bs[0] == "/":
        buts.append(div(int(bs[1:])))
    elif bs[0] == "*":
        buts.append(mult(int(bs[1:])))
    else:
        buts.append(append(int(bs)))

nums = set()
for i in range(len(buts)):
    for j in range(len(buts)):
        for k in range(len(buts)):
            nums.add(buts[k](buts[j](buts[i](0))))

print(sum(nums))
