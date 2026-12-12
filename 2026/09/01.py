G = {i + j * 1j: c for i, r in enumerate(open(0)) for j, c in enumerate(r.strip())}
D = (-1, 1j, 1, -1j)

cm = {
    frozenset([-1, 1]): "|",
    frozenset([-1j, 1j]): "-",
    frozenset([1j, 1]): "F",
    frozenset([-1j, 1]): "7",
    frozenset([-1, 1j]): "L",
    frozenset([-1, -1j]): "J",
}
rcm = {v: k for k, v in cm.items()}
cf = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

changed = True
while changed:
    changed = False
    for p, j in G.items():
        if j != ".":
            continue

        n = {d: G[p + d] for d in D if p+d in G}
        o = [d for d, g in n.items() if g == "." or -d in rcm.get(g, ())]
        c = [d for d in o if n[d] != "."]
        d = o if len(o) == 2 else c
        if len(d) == 2:
            G[p] = cm[frozenset(d)]
            changed = True
            break

print(int(sum(cf[v] * (1 + k.imag * 1000 + k.real) for k,v in G.items() if v in cf)))
