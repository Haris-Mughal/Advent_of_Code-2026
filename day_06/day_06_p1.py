
from collections import defaultdict, deque

def solve():
    graph = defaultdict(set)

    with open("day_06/input.txt", "r") as f:
        for line in f:
            node, neighbors = line.strip().split("-")
            graph[node].update(neighbors.split(","))

            for neighbor in neighbors.split(","):
                graph[neighbor].add(node)

    corners = [
        node for node, neighbors in graph.items()
        if len(neighbors) == 2
    ]

    max_dist = defaultdict(int)

    for corner in corners:
        distances = {corner: 0}
        queue = deque([corner])

        while queue:
            current = queue.popleft()

            for neighbor in graph[current]:
                if neighbor not in distances:
                    distances[neighbor] = distances[current] + 1
                    queue.append(neighbor)

        for node, distance in distances.items():
            max_dist[node] = max(max_dist[node], distance)

    center = min(max_dist, key=max_dist.get)

    print(center)


if __name__ == "__main__":
    solve()
