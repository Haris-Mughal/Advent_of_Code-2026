import sys
from collections import deque

def solveDay_09(filename="day_09/input.txt"):
    with open(filename, "r") as f:
        grid = [line.strip() for line in f if line.strip()]

    if not grid:
        raise ValueError("Input file is empty.")

    H, W = len(grid), len(grid[0])

    if any(len(row) != W for row in grid):
        raise ValueError("Grid must be rectangular.")

    U, D, L, R = 1, 2, 4, 8

    masks = (3, 12, 10, 6, 9, 5, 0)
    costs = (2, 3, 5, 7, 11, 13, 0)

    tile_id = {
        '|': 0,
        '-': 1,
        'F': 2,
        '7': 3,
        'L': 4,
        'J': 5,
        '#': 6,
    }

    directions = (
        (-1, 0, U),
        (1, 0, D),
        (0, -1, L),
        (0, 1, R),
    )

    opposite = (1, 0, 3, 2)

    N = H * W
    ALL = (1 << 6) - 1

    edge_masks = [0] * 4

    for d, (_, _, bit) in enumerate(directions):
        for s, mask in enumerate(masks):
            if mask & bit:
                edge_masks[d] |= 1 << s

    domains = [0] * N
    neighbors = [[] for _ in range(N)]
    trace_count = 0

    for r in range(H):
        for c in range(W):
            i = r * W + c
            ch = grid[r][c]

            if ch == '.':
                domains[i] = ALL
                trace_count += 1
            elif ch in tile_id:
                domains[i] = 1 << tile_id[ch]
                if ch != '#':
                    trace_count += 1
            else:
                raise ValueError(f"Invalid tile: {ch}")

            for d, (dr, dc, bit) in enumerate(directions):
                nr, nc = r + dr, c + dc

                if 0 <= nr < H and 0 <= nc < W:
                    neighbors[i].append((nr * W + nc, d))
                else:
                    domains[i] &= ~edge_masks[d]

            if domains[i] == 0:
                raise ValueError(
                    f"Invalid boundary at row {r}, column {c}"
                )

    support = [[0, 0] for _ in range(4)]

    for d, (_, _, bit) in enumerate(directions):
        opposite_bit = directions[opposite[d]][2]

        for connected in (0, 1):
            allowed = 0

            for s, mask in enumerate(masks):
                if bool(mask & opposite_bit) == bool(connected):
                    allowed |= 1 << s

            support[d][connected] = allowed

    initial_arcs = [
        (i, j, d)
        for i in range(N)
        for j, d in neighbors[i]
    ]

    def propagate(dom):

        queue = deque(initial_arcs)

        while queue:
            i, j, d = queue.popleft()

            current = dom[i]
            neighbor = dom[j]
            allowed = 0

            remaining = current

            while remaining:
                bit = remaining & -remaining
                s = bit.bit_length() - 1
                remaining ^= bit

                connected = bool(masks[s] & directions[d][2])

                if neighbor & support[d][connected]:
                    allowed |= bit

            if allowed == current:
                continue

            if allowed == 0:
                return False

            dom[i] = allowed

            for k, nd in neighbors[i]:
                if k != j:
                    queue.append((k, i, opposite[nd]))

        return True

    def check_global_constraints(dom):

        forced = [[] for _ in range(N)]

        for i in range(N):
            if dom[i] & (dom[i] - 1) == 0 and dom[i] == (1 << 6):
                continue

            for j, d in neighbors[i]:
                if i < j and (dom[i] & edge_masks[d]) == dom[i]:
                    forced[i].append(j)
                    forced[j].append(i)

        visited = bytearray(N)

        for start in range(N):
            if visited[start] or dom[start] == (1 << 6):
                continue

            stack = [start]
            visited[start] = 1
            component_size = 0
            closed = True

            while stack:
                u = stack.pop()
                component_size += 1

                if len(forced[u]) != 2:
                    closed = False

                for v in forced[u]:
                    if not visited[v]:
                        visited[v] = 1
                        stack.append(v)

            if closed and component_size != trace_count:
                return False

        start = next(
            (i for i in range(N) if dom[i] != (1 << 6)),
            -1
        )

        if start == -1:
            return False

        visited = bytearray(N)
        stack = [start]
        visited[start] = 1
        reached = 0

        while stack:
            i = stack.pop()
            reached += 1

            for j, d in neighbors[i]:
                if visited[j]:
                    continue

                if dom[i] & edge_masks[d] and \
                   dom[j] & edge_masks[opposite[d]]:
                    visited[j] = 1
                    stack.append(j)

        return reached == trace_count

    def search(dom):
        if not propagate(dom):
            return None

        if any(domain == 0 for domain in dom):
            return None

        if not check_global_constraints(dom):
            return None

        best = -1
        best_size = 7

        for i, domain in enumerate(dom):
            size = domain.bit_count()

            if 1 < size < best_size:
                best = i
                best_size = size

        if best == -1:
            return dom

        candidates = dom[best]

        while candidates:
            bit = candidates & -candidates
            candidates ^= bit

            child = dom.copy()
            child[best] = bit

            result = search(child)

            if result is not None:
                return result

        return None

    sys.setrecursionlimit(max(10000, N * 2))

    solution = search(domains)

    if solution is None:
        raise ValueError("No single-loop solution exists.")

    total = 0

    for i, domain in enumerate(solution):
        if domain == 0:
            raise ValueError(
                f"Empty domain at row {i // W}, column {i % W}"
            )

        if domain == (1 << 6):
            continue

        if domain & (domain - 1):
            raise ValueError(
                f"Unresolved domain at row {i // W}, column {i % W}"
            )

        s = domain.bit_length() - 1
        r, c = divmod(i, W)

        total += costs[s] * (1 + r + 1000 * c)

    print(f"Total printing time: {total}")
    print(f"Trace cells repaired: {trace_count}")

    return total


if __name__ == "__main__":
    solveDay_09()
