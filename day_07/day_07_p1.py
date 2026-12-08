
from collections import defaultdict, deque
from fractions import Fraction
from pathlib import Path
import re


def solve():
    lines = Path("day_07/input.txt").read_text().splitlines()

    absolute = {}
    rules = {}
    dependents = defaultdict(list)
    remaining = {}

    for line in lines:
        if not line:
            continue

        name, expr = line.split(" is ", 1)

        if expr.startswith("at"):
            x, y = map(int, expr[3:].split(","))
            absolute[name] = (Fraction(x), Fraction(y))

        elif " from " in expr:
            offset, parent = expr.split(" from ")
            dx, dy = map(int, offset.split(","))

            rules[name] = (1, parent, dx, dy)
            remaining[name] = 1
            dependents[parent].append(name)

        else:
            a, b = expr[8:].split(" and ")

            rules[name] = (2, a, b)
            remaining[name] = 2

            dependents[a].append(name)
            dependents[b].append(name)

    coords = absolute.copy()
    queue = deque(absolute)

    while queue:
        parent = queue.popleft()
        px, py = coords[parent]

        for name in dependents[parent]:
            remaining[name] -= 1

            if remaining[name] != 0:
                continue

            rule = rules[name]

            if rule[0] == 1:
                _, _, dx, dy = rule
                coords[name] = (px + dx, py + dy)

            else:
                _, a, b = rule
                ax, ay = coords[a]
                bx, by = coords[b]

                coords[name] = (
                    (ax + bx) / 2,
                    (ay + by) / 2
                )

            if name == "SHOVEL":
                x, y = coords[name]
                print(f"SHOVEL: {x}, {y}")
                return

            queue.append(name)

    if "SHOVEL" not in coords:
        raise ValueError("SHOVEL could not be resolved")


if __name__ == "__main__":
    solve()
