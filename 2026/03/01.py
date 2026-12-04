G = {i + j * 1j for i, r in enumerate(open('input.txt')) for j, c in enumerate(r.strip()) if c == "#"}
M = 142 # maybe add 1

count = 0
for p in G:
    for d in range(1, M):
        c = {p + d, p + d * 1j, p + (d + d * 1j), p}
        if c <= G:
            count += 1
print(count)