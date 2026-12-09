I = open(0).read().splitlines()

seed = I[0].split(" ")[1]
start = int(I[1].split(" ")[2])
length = int(I[2].split(" ")[2])

print(seed, start, length)

i = 0
while len(seed) < start + length:
    t = seed[i:2*i+1]
    seed += t[::-1]
    i += 1

print(seed[start-1:start-1+length])