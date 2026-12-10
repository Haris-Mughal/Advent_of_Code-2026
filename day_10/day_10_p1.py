
from collections import deque
from math import prod


def solve_region(lines):
    grid = [row.strip() for row in lines]
    h, w = len(grid), len(grid[0])

    robots = []
    shelters = set()

    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            pos = r * w + c
            if ch == '@':
                robots.append(pos)
            elif ch == 'S':
                shelters.add(pos)

    total = 0

    for start in robots:
        visited = bytearray(h * w)
        visited[start] = 1

        q = deque([start])
        distance = 0

        while q:
            for _ in range(len(q)):
                pos = q.popleft()

                if pos in shelters:
                    total += distance
                    break

                r, c = divmod(pos, w)

                if r > 0:
                    nxt = pos - w
                    if not visited[nxt] and grid[r - 1][c] != '#':
                        visited[nxt] = 1
                        q.append(nxt)

                if r + 1 < h:
                    nxt = pos + w
                    if not visited[nxt] and grid[r + 1][c] != '#':
                        visited[nxt] = 1
                        q.append(nxt)

                if c > 0:
                    nxt = pos - 1
                    if not visited[nxt] and grid[r][c - 1] != '#':
                        visited[nxt] = 1
                        q.append(nxt)

                if c + 1 < w:
                    nxt = pos + 1
                    if not visited[nxt] and grid[r][c + 1] != '#':
                        visited[nxt] = 1
                        q.append(nxt)
            else:
                distance += 1
                continue

            break

    return total


def solve():
    with open("day_10/input.txt", "r") as f:
        regions = f.read().strip().split("\n\n")

    answers = [
        solve_region(region.splitlines())
        for region in regions
    ]

    for i, answer in enumerate(answers, 1):
        print(f"Region {i}: {answer}")

    print(f"\nFinal Answer: {prod(answers)}")


if __name__ == "__main__":
    solve()
