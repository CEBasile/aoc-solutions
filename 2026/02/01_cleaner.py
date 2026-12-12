P = open('input.txt').read().strip()
p = "roygbv"

count = 0
n = "r"
for c in P:
    ni = p.index(n)
    ci = p.index(c)
    if ci > ni:
        count += ci - ni
    else:
        count += ci - ni + 6
    n = c

print(count)