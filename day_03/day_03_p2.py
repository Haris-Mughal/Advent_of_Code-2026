
def solve():
    with open("day_03/input.txt", "r") as f:
        grid = [line.strip() for line in f if line.strip()]

    trees = [
        (r, c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch == '#'
    ]

    tree_set = set(trees)
    n = len(trees)

    count = 0

    for i in range(n):
        r1, c1 = trees[i]

        for j in range(i + 1, n):
            r2, c2 = trees[j]

            dr = r2 - r1
            dc = c2 - c1

            ar = r1 + r2 - dc
            ac = c1 + c2 + dr

            br = r1 + r2 + dc
            bc = c1 + c2 - dr

            if ar % 2 != 0 or ac % 2 != 0:
                continue

            if br % 2 != 0 or bc % 2 != 0:
                continue

            a = (ar // 2, ac // 2)
            b = (br // 2, bc // 2)

            if a in tree_set and b in tree_set:
                count += 1

    print(count // 2)


if __name__ == "__main__":
    solve()
