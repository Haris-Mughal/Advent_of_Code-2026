
from collections import defaultdict, deque
from fractions import Fraction
from pathlib import Path
import re

TARGET = "X"


def solve():
    with open("day_07/input.txt", "r") as f:
        lines = f.read().splitlines()

    at_re = re.compile(r"(\w+) is at ([+-]?\d+),([+-]?\d+)")
    offset_re = re.compile(
        r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)"
    )
    mid_re = re.compile(r"(\w+) is between (\w+) and (\w+)")

    equations = []

    for line in lines:
        if not line:
            continue

        m = at_re.fullmatch(line)

        if m:
            name, x, y = m.groups()
            equations.append(({name: 1}, int(x), int(y)))
            continue

        m = offset_re.fullmatch(line)

        if m:
            name, dx, dy, base = m.groups()

            coeff = defaultdict(int)
            coeff[name] += 1
            coeff[base] -= 1

            coeff = {k: v for k, v in coeff.items() if v}

            equations.append((coeff, int(dx), int(dy)))
            continue

        m = mid_re.fullmatch(line)

        if m:
            name, a, b = m.groups()

            coeff = defaultdict(int)
            coeff[name] += 2
            coeff[a] -= 1
            coeff[b] -= 1

            coeff = {k: v for k, v in coeff.items() if v}

            equations.append((coeff, 0, 0))

    dependents = defaultdict(list)

    for i, (coeff, _, _) in enumerate(equations):
        for name in coeff:
            dependents[name].append(i)

    variables = {TARGET}
    visited = set()
    q = deque([TARGET])

    while q:
        name = q.popleft()

        for i in dependents[name]:
            if i in visited:
                continue

            visited.add(i)

            coeff = equations[i][0]

            for other in coeff:
                if other not in variables:
                    variables.add(other)
                    q.append(other)

    names = sorted(variables)
    index = {name: i for i, name in enumerate(names)}

    rows = []

    for i in visited:
        coeff, x, y = equations[i]

        row = {
            index[name]: Fraction(value)
            for name, value in coeff.items()
        }

        rows.append([row, Fraction(x), Fraction(y)])

    m = len(rows)
    n = len(names)

    pivot_rows = {}
    rank = 0

    for col in range(n):
        pivot = -1
        best = float("inf")

        for i in range(rank, m):
            row = rows[i][0]

            if col in row and len(row) < best:
                pivot = i
                best = len(row)

        if pivot == -1:
            continue

        rows[rank], rows[pivot] = rows[pivot], rows[rank]

        pd, px, py = rows[rank]
        pv = pd[col]

        if pv != 1:
            inv = 1 / pv
            pd = {k: v * inv for k, v in pd.items()}
            px *= inv
            py *= inv
            rows[rank] = [pd, px, py]

        for i in range(rank + 1, m):
            d, x, y = rows[i]
            factor = d.get(col)

            if not factor:
                continue

            nd = d.copy()

            for k, v in pd.items():
                value = nd.get(k, Fraction(0)) - factor * v

                if value:
                    nd[k] = value
                else:
                    nd.pop(k, None)

            rows[i] = [
                nd,
                x - factor * px,
                y - factor * py
            ]

        pivot_rows[col] = rank
        rank += 1

        if rank == m:
            break

    for d, x, y in rows[rank:]:
        if not d and (x or y):
            raise ValueError("Inconsistent location instructions")

    for col in reversed(pivot_rows):
        r = pivot_rows[col]
        pd, px, py = rows[r]

        for i in range(r):
            d, x, y = rows[i]
            factor = d.get(col)

            if not factor:
                continue

            nd = d.copy()

            for k, v in pd.items():
                value = nd.get(k, Fraction(0)) - factor * v

                if value:
                    nd[k] = value
                else:
                    nd.pop(k, None)

            rows[i] = [
                nd,
                x - factor * px,
                y - factor * py
            ]

    target_idx = index[TARGET]

    if target_idx not in pivot_rows:
        raise ValueError("X is not uniquely determined")

    d, x, y = rows[pivot_rows[target_idx]]

    if set(d) != {target_idx}:
        raise ValueError("X depends on undetermined locations")

    def fmt(v):
        return str(v.numerator) if v.denominator == 1 else str(v)

    print(f"X: {fmt(x)},{fmt(y)}")


if __name__ == "__main__":
    solve()
