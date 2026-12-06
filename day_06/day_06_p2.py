
from collections import defaultdict, deque


def bfs(graph, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()

        for neighbor in graph[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)

    return distances


def solve():
    graph = defaultdict(set)

    with open("day_06/input.txt", "r") as f:
        for line in f:
            node, neighbors = line.strip().split("-")

            for neighbor in neighbors.split(","):
                graph[node].add(neighbor)
                graph[neighbor].add(node)

    corners = [
        node for node, neighbors in graph.items()
        if len(neighbors) == 2
    ]

    A = corners[0]
    dist_A = bfs(graph, A)

    adjacent = sorted(
        (dist_A[c], c) for c in corners if c != A
    )

    L, B = adjacent[0]
    _, C = adjacent[1]

    dist_B = bfs(graph, B)
    dist_C = bfs(graph, C)

    coordinates = {}

    for node in graph:
        dA = dist_A[node]
        dB = dist_B[node]
        dC = dist_C[node]

        x = (dA - dB + L) // 2
        y = (dA - dC + L) // 2

        coordinates[node] = (x, y)

    target = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }

    x1, y1 = coordinates["1"]
    x2, y2 = coordinates["2"]
    x3, y3 = coordinates["3"]

    v2 = (x2 - x1, y2 - y1)
    v3 = (x3 - x1, y3 - y1)

    t2 = (
        target["2"][0] - target["1"][0],
        target["2"][1] - target["1"][1]
    )

    t3 = (
        target["3"][0] - target["1"][0],
        target["3"][1] - target["1"][1]
    )

    transforms = [
        lambda x, y: (x, y),
        lambda x, y: (-y, x),
        lambda x, y: (-x, -y),
        lambda x, y: (y, -x),
        lambda x, y: (-x, y),
        lambda x, y: (x, -y),
        lambda x, y: (y, x),
        lambda x, y: (-y, -x),
    ]

    for transform in transforms:
        if transform(*v2) == t2 and transform(*v3) == t3:
            break
    else:
        raise ValueError("No valid orientation found")

    x, y = coordinates["2026"]

    dx, dy = transform(x - x1, y - y1)

    result_x = target["1"][0] + dx
    result_y = target["1"][1] + dy

    print(f"{result_x},{result_y}")


if __name__ == "__main__":
    solve()
