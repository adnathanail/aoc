from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=5)
inp = puzzle.input_data

def append(A):
    return lambda curr : curr * 10 + A

but = append(3)
print(but(0))
print(but(3))

def mult(A):
    return lambda curr : curr * A

but = mult(11)
print(but(0))
print(but(123))

def div(A):
    return lambda curr : curr // A

but = div(7)
print(but(118))
print(but(16))

def repl(A, B):
    A, B = str(A), str(B)
    return lambda curr : int(str(curr).replace(A, B))

but = repl(1, 8)
print(but(101))
but = repl(0, 8)
print(but(0))

def octt():
    return lambda curr : int(oct(curr)[2:])

but = octt()
print(but(123))
print(but(173))

def bksp():
    return lambda curr : curr // 10

but = bksp()
print(but(26))
print(but(2))