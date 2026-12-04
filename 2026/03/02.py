from itertools import combinations

G = {i + j * 1j for i, r in enumerate(open('input.txt')) for j, c in enumerate(r.strip()) if c == "#"}

count = 0
for x, y in combinations(G, 2):
    m = (x + y) / 2 # midpoint
    l = (x - y) / 2 # lenth
    a = m + l * 1j # rotate cw
    b = m + l * -1j # rotate ccw

    if a in G and b in G:
        count += 1
print(count/2)