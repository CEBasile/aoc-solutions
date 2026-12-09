I = open(0).read()

coords = {}
def resolve(id: str):
    for line in I.split("\n"):
        if line.split()[0] == id:
            if "is at" in line:
                coord = complex(*map(float, line.split()[-1].split(',')))
            elif "between" in line:
                tmp = line.split()
                coord = (resolve(tmp[-3]) + resolve(tmp[-1])) / 2 
            elif "from" in line:
                tmp = line.split()
                tmp2 = tmp[2]
                real, imag = tmp2.split(",")
                c = complex(int(real), int(imag))
                coord = c + resolve(tmp[-1])
            else:
                print(f"ruh-roh: {line}")
            coords[id] = coord
            return coord

answer = resolve("SHOVEL")
print(answer)
