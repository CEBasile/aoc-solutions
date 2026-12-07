from collections import defaultdict
from itertools import combinations

G = open(0).read()

A = defaultdict(list)
As = defaultdict(set)


def straight(c, n, p):
    return As[n] & As[p] == {c}


for line in G.split():
    a, b = line.split("-")
    for n in b.split(","):
        A[a].append(n)
        A[n].append(a)
        As[a].add(n)
        As[n].add(a)


p = next(
    (l for l in A if len(A[l]) == 2),
)  # arbitrary corner
c = next(iter(A[p]))  # arbitrary neighbor
d = 1  # arbitary direction
grid = {p: complex(0), c: complex(1)}

while True:
    nbrs = [n for n in A[c] if n not in grid]
    # Done when no lights are unassigned
    if not nbrs:
        break

    # Find the next "straight" neighbor
    if len(nbrs) > 1:
        for n in nbrs:
            if straight(c, n, p):
                grid[n] = grid[c] + d
                p = c
                c = n
                break
    else:
        # only remaining neighbor is a turn
        d *= 1j
        grid[nbrs[0]] = grid[c] + d
        p = c
        c = nbrs[0]

for l in ("1", "2", "3", "1352"):
    print(f"{l}: {grid[l]}")

ng = {"1": 47 + 30 * 1j, "2": 29 + 59 * 1j, "3": 56 + 35 * 1j}

print("Old")
for p in combinations("123", 2):
    d = grid[p[1]] - grid[p[0]]
    print(f"{p[0]}->{p[1]}: {d}")

print("New")
for p in combinations("123", 2):
    d = ng[p[1]] - ng[p[0]]
    print(f"{p[0]}->{p[1]}: {d}")

# My transformation is just  y=-x
offset = ng["1"] - grid["1"].conjugate() * -1j
print(f"Offset: {offset}")
# See if this works
for l in "123":
    print(f"{l}: {grid[l].conjugate() * -1j + offset}")
print(f"New 2026: {grid['2026'].conjugate() * -1j + offset}")
