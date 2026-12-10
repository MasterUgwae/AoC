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


outs = set()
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

for func1 in funcs:
    for func2 in funcs:
        for func3 in funcs:
            outs.add(func1(func2(func3("0"))))

print(sum(int(i) for i in outs))
