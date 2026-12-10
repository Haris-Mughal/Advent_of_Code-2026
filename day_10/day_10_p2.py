
from collections import deque
from heapq import heappush, heappop
from math import prod


def solve_region(lines):
    grid = [row.strip() for row in lines]
    h, w = len(grid), len(grid[0])
    n = h * w

    blocked = bytearray(n)
    robots = []
    shelters = set()

    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            p = r * w + c

            if ch == '#':
                blocked[p] = 1
            elif ch == '@':
                robots.append(p)
            elif ch == 'S':
                shelters.add(p)

    if len(robots) != len(shelters):
        raise ValueError("Robot and shelter counts differ")

    adj = [None] * n

    for r in range(h):
        base = r * w

        for c in range(w):
            p = base + c

            if blocked[p]:
                continue

            adj[p] = (
                p - w if r > 0 and not blocked[p - w] else -1,
                p + w if r + 1 < h and not blocked[p + w] else -1,
                p - 1 if c > 0 and not blocked[p - 1] else -1,
                p + 1 if c + 1 < w and not blocked[p + 1] else -1
            )

    nearest = [-1] * n
    q = deque()

    for s in shelters:
        nearest[s] = 0
        q.append(s)

    while q:
        p = q.popleft()
        nd = nearest[p] + 1

        for nxt in adj[p]:
            if nxt != -1 and nearest[nxt] == -1:
                nearest[nxt] = nd
                q.append(nxt)

    start = tuple(sorted(robots))

    def heuristic(state):
        return max(nearest[p] for p in state)

    heap = [(heuristic(start), 0, start)]
    best = {start: 0}

    while heap:
        _, cost, state = heappop(heap)

        if best.get(state) != cost:
            continue

        if all(p in shelters for p in state):
            return cost

        occupied = set(state)

        for direction in range(4):
            nxt_state = []

            for p in state:
                nxt = adj[p][direction]

                if nxt != -1 and nxt not in occupied:
                    nxt_state.append(nxt)
                else:
                    nxt_state.append(p)

            nxt_state = tuple(sorted(nxt_state))
            new_cost = cost + 1

            if new_cost < best.get(nxt_state, 10**9):
                best[nxt_state] = new_cost

                priority = new_cost + heuristic(nxt_state)
                heappush(heap, (priority, new_cost, nxt_state))

    raise ValueError("No solution found")


def solve():
    with open("day_10/input.txt", "r") as f:
        regions = f.read().strip().split("\n\n")

    answers = []

    for i, region in enumerate(regions, 1):
        answer = solve_region(region.splitlines())
        answers.append(answer)
        print(f"Region {i}: {answer}")

    print("\nFinal Answer:", prod(answers))


if __name__ == "__main__":
    solve()
