from collections import defaultdict

G = open(0).read()

A = defaultdict(set)


def straight(c, n, p):
    return A[n] & A[p] == {c}


def dfs(c, p):
    for n in A[c]:
        if n != p and straight(c, n, p):
            return 1 + dfs(n, c)
    return 1


for line in G.split():
    a, b = line.split("-")
    for n in b.split(","):
        A[a].add(n)
        A[n].add(a)

for c in A:
    r = [dfs(n, c) for n in A[c]]
    if len(r) == 4 and len(set(r)) == 1:
        print(c)
