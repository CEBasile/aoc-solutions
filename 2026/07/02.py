from z3 import Real, Solver, sat

I = open(0).read().splitlines()

s = Solver()

for line in I:
    tmp = line.split()
    id = tmp[0]
    ix = f"{id}_x"
    iy = f"{id}_y"
    if "is at" in line:
        x, y = map(int, tmp[-1].split(','))
        s.add(Real(ix) == x)
        s.add(Real(iy) == y)
    elif "between" in line:
        ax, ay = f"{tmp[-3]}_x", f"{tmp[-3]}_y"
        bx, by = f"{tmp[-1]}_x", f"{tmp[-1]}_y"
        s.add(Real(ix) == (Real(bx) + Real(ax)) / 2)
        s.add(Real(iy) == (Real(by) + Real(ay)) / 2)
    elif "from" in line:
        x, y = map(int, tmp[2].split(','))
        bx, by = f"{tmp[-1]}_x", f"{tmp[-1]}_y"
        s.add(Real(ix) == Real(bx) + x)
        s.add(Real(iy) == Real(by) + y)
    else:
        print(f"ruh-roh: {line}")

print(s.check())
m = s.model()
print(f"{m[Real("X_x")]},{m[Real("X_y")]}")