import sys

sys.setrecursionlimit(100000)

def times(s: str, n: int):
    return str(int(s) * n)


def div(s: str, n: int):
    return str(int(int(s) / n))


def bksp(s: str):
    if len(s) == 1:
        return "0"
    return s[:-1]


def rep(s: str, n1: int, n2: int):
    return s.replace(str(n1), str(n2))


def octal(s: str):
    return oct(int(s))[2:]


def num(s: str, n: int):
    if s == "0":
        return str(n)
    return s + str(n)


outs = set("0")
funcs = [
    lambda s: times(s, 7),
    lambda s: times(s, 8),
    lambda s: bksp(s),
    lambda s: rep(s, 0, 1),
    lambda s: rep(s, 1, 9),
    lambda s: octal(s),
    lambda s: num(s, 8),
    lambda s: div(s, 2),
    lambda s: num(s, 9),
]
global c
c=0

def applyfuncs(s: str, outs:set[str]) -> set[str]:
    for func in funcs:
        if func(s) in outs:
            continue
        if int(func(s))<10000:
            outs.add(func(s))
            outs = outs.union(applyfuncs(func(s), outs))
    return outs
print(sum(int(i) for i in applyfuncs("0",outs)))
