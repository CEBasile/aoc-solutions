I = open(0).read().splitlines()

seed = I[0].split(" ")[1]
start = int(I[1].split(" ")[2])
length = int(I[2].split(" ")[2])

L = len(seed)
T = lambda n: n * (n + 1) // 2
Tp = lambda p: (int((8 * p + 1) ** 0.5) - 1) // 2

r = ""
for i in range(100000000000000 + start - 1, 100000000000000 + start + length - 1):
    while i >= L:
        print(i, L, i - L)
        b = Tp(i - L) + 1
        o = i - L - T(b - 1)
        i = 2*(b - 1) - o
        print(i)
    print(f"{seed[i]}\n")
    r += seed[i]

print(r)