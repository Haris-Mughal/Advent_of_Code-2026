
import re
import heapq
from collections import deque

SIZE = 19
MID = SIZE // 2
INF = 10**100

PORTALS = (
    MID,
    MID * SIZE + SIZE - 1,
    (SIZE - 1) * SIZE + MID,
    MID * SIZE,
)


def parse_rooms(filename):
    with open(filename, encoding="utf-8") as f:
        text = f.read()

    rooms = {}

    pattern = re.compile(
        r'Room "([^"]+)":\s*(.*?)(?=\nRoom "[^"]+":|\Z)',
        re.S
    )

    for name, body in pattern.findall(text):
        rows = [
            line.strip()
            for line in body.splitlines()
            if line.strip() and not line.strip().startswith("```")
        ]

        recursive = rows[:SIZE]
        mundane = rows[SIZE:SIZE * 2]

        if len(recursive) != SIZE or len(mundane) != SIZE:
            raise ValueError(f"Invalid room definition: {name}")

        if any(len(row) != SIZE for row in recursive + mundane):
            raise ValueError(f"Invalid row width: {name}")

        rooms[name] = (recursive, mundane)

    return rooms


def base_matrix(maze):

    floor = "".join(maze)
    result = [[INF] * 4 for _ in range(4)]

    for source, start in enumerate(PORTALS):
        if floor[start] != ".":
            raise ValueError("Invalid portal position")

        dist = [-1] * (SIZE * SIZE)
        dist[start] = 0

        queue = deque([start])

        while queue:
            p = queue.popleft()
            r, c = divmod(p, SIZE)
            nd = dist[p] + 1

            if r > 0 and floor[p - SIZE] == "." and dist[p - SIZE] < 0:
                dist[p - SIZE] = nd
                queue.append(p - SIZE)

            if r + 1 < SIZE and floor[p + SIZE] == "." and dist[p + SIZE] < 0:
                dist[p + SIZE] = nd
                queue.append(p + SIZE)

            if c > 0 and floor[p - 1] == "." and dist[p - 1] < 0:
                dist[p - 1] = nd
                queue.append(p - 1)

            if c + 1 < SIZE and floor[p + 1] == "." and dist[p + 1] < 0:
                dist[p + 1] = nd
                queue.append(p + 1)

        for target, p in enumerate(PORTALS):
            if dist[p] >= 0:
                result[source][target] = dist[p]

    return result


def expand_one_level(layout, old_matrices):

    n = SIZE * SIZE * 4
    graph = [[] for _ in range(n)]

    for r in range(SIZE):
        for c in range(SIZE):
            name = layout[r][c]
            matrix = old_matrices[name]

            base = (r * SIZE + c) * 4

            for a in range(4):
                for b in range(a + 1, 4):
                    w = matrix[a][b]

                    if w < INF:
                        graph[base + a].append((base + b, w))
                        graph[base + b].append((base + a, w))

            if c + 1 < SIZE:
                right = base + 4

                graph[base + 1].append((right + 3, 1))
                graph[right + 3].append((base + 1, 1))

            if r + 1 < SIZE:
                below = base + SIZE * 4

                graph[base + 2].append((below, 1))
                graph[below].append((base + 2, 1))

    external = (
        MID * 4,
        (MID * SIZE + SIZE - 1) * 4 + 1,
        ((SIZE - 1) * SIZE + MID) * 4 + 2,
        (MID * SIZE) * 4 + 3,
    )

    result = [[INF] * 4 for _ in range(4)]

    for si, source in enumerate(external):
        dist = [INF] * n
        dist[source] = 0

        pq = [(0, source)]

        while pq:
            d, u = heapq.heappop(pq)

            if d != dist[u]:
                continue

            for v, weight in graph[u]:
                nd = d + weight

                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))

        for ti, target in enumerate(external):
            result[si][ti] = dist[target]

    return result


def solve():
    rooms = parse_rooms("day_12/input.txt")

    matrices = {
        name: base_matrix(mundane)
        for name, (_, mundane) in rooms.items()
    }

    for _ in range(9):
        matrices = {
            name: expand_one_level(recursive, matrices)
            for name, (recursive, _) in rooms.items()
        }

    answer = matrices["T"][3][1]

    print(f"Answer: {answer}")
    return answer


if __name__ == "__main__":
    solve()
