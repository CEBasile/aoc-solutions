from functools import partial, reduce
from itertools import chain, product
from operator import mul

B = open(0).read().strip()


def bksp(input):
    if input > 9:
        return int(str(input)[:-1])
    else:
        return 0


def octal(input):
    return int(format(input, "o"))


def replace(a, b, input):
    return int(str(input).replace(a, b))


def append(a, input):
    if not input:
        return a
    else:
        return int(f"{input}{a}")


def div(a, b):
    return b // a


f = []
for b in B.split():
    b = b[1:-1]

    if b == "bksp":
        f.append(bksp)
    elif b == "oct":
        f.append(octal)
    elif b[1:3] == "->":
        f.append(partial(replace, b[0], b[3]))
    elif b[0] == "/":
        f.append(partial(div, int(b[1])))
    elif b[0] == "*":
        f.append(partial(mul, int(b[1])))
    else:
        f.append(partial(append, int(b)))

result = sum(
    set(
        reduce(lambda x, F: F(x), combo, 0)
        for combo in chain.from_iterable(product(f, repeat=r) for r in range(1, 4))
    )
)

print(result)
