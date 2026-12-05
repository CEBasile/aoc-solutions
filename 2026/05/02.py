from functools import partial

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
    return int(f"{input}{a}")


def div(a, b):
    return b // a


def mult(a, b):
    return a * b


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
        f.append(partial(mult, int(b[1])))
    else:
        f.append(partial(append, int(b)))

nums = set([0])
queue = [0]
while queue:
    current = queue.pop()

    for op in f:
        r = op(current)
        if r > 9999 or r in nums:
            continue
        queue.append(r)
        nums.add(r)
print(sum(nums))
