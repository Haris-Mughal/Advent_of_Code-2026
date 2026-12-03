
def solve():
    with open("day_03/input.txt", "r") as f:
        grid = [line.strip() for line in f if line.strip()]

    rows = len(grid)
    cols = len(grid[0])

    trees = [
        {c for c in range(cols) if grid[r][c] == '#'}
        for r in range(rows)
    ]

    count = 0

    for r in range(rows):
        for c in trees[r]:

            max_d = min(rows - 1 - r, cols - 1 - c)

            for d in range(1, max_d + 1):

                if (
                    c + d in trees[r]
                    and c in trees[r + d]
                    and c + d in trees[r + d]
                ):
                    count += 1

    print(count)


if __name__ == "__main__":
    solve()
