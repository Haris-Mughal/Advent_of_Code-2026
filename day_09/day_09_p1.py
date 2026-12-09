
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
        (-1, 0, U, D),
        (1, 0, D, U),
        (0, -1, L, R),
        (0, 1, R, L),
    )

    opposite = (1, 0, 3, 2)

    N = H * W
    ALL = (1 << 6) - 1

    domains = [0] * N

    for r in range(H):
        for c in range(W):
            ch = grid[r][c]
            i = r * W + c

            if ch == '.':
                domains[i] = ALL
            elif ch in tile_id:
                domains[i] = 1 << tile_id[ch]
            else:
                raise ValueError(f"Invalid tile: {ch}")

    support = [[0, 0] for _ in range(4)]

    for d, (_, _, bit, opposite_bit) in enumerate(directions):
        for connected in (0, 1):
            compatible = 0

            for s, mask in enumerate(masks):
                if bool(mask & opposite_bit) == bool(connected):
                    compatible |= 1 << s

            support[d][connected] = compatible

    neighbors = [[] for _ in range(N)]

    for r in range(H):
        for c in range(W):
            i = r * W + c
            domain = domains[i]

            for d, (dr, dc, bit, _) in enumerate(directions):
                nr = r + dr
                nc = c + dc

                if 0 <= nr < H and 0 <= nc < W:
                    j = nr * W + nc
                    neighbors[i].append((j, d))
                else:
                    for s, mask in enumerate(masks):
                        if mask & bit:
                            domain &= ~(1 << s)

            domains[i] = domain

            if domain == 0:
                raise ValueError(
                    f"Invalid boundary at row {r}, column {c}"
                )

    queue = deque()

    for i in range(N):
        for j, d in neighbors[i]:
            queue.append((i, j, d))

    while queue:
        i, j, d = queue.popleft()

        domain = domains[i]
        neighbor = domains[j]

        new_domain = 0
        remaining = domain

        while remaining:
            bit = remaining & -remaining
            s = bit.bit_length() - 1
            remaining ^= bit

            connected = bool(masks[s] & directions[d][2])

            if neighbor & support[d][connected]:
                new_domain |= bit

        if new_domain == domain:
            continue

        if new_domain == 0:
            raise ValueError(
                f"Inconsistent traces near row {i // W}, "
                f"column {i % W}"
            )

        domains[i] = new_domain

        for k, nd in neighbors[i]:
            if k != j:
                queue.append((k, i, opposite[nd]))

    total = 0
    known = 0
    unknown = 0

    for i, domain in enumerate(domains):
        if domain & (domain - 1):
            unknown += 1
            continue

        s = domain.bit_length() - 1

        if s == 6:
            continue

        r, c = divmod(i, W)

        total += costs[s] * (1 + r + 1000 * c)
        known += 1

    print(f"Total printing time: {total}")
    print(f"Known traces: {known}")
    print(f"Undetermined cells: {unknown}")


if __name__ == "__main__":
    solveDay_09()
