
from math import isqrt
import re


def get_char(seed, pos):
    m = len(seed)

    while pos >= m:
        q = pos - m

        n = (isqrt(8 * q + 1) + 1) // 2

        old_len = m + n * (n - 1) // 2

        offset = pos - old_len
        pos = 2 * n - 2 - offset

    return seed[pos]


def solve():
    with open("day_08/input.txt", "r") as f:
        lines = [line.strip() for line in f if line.strip()]

    seed = lines[0].split(":", 1)[-1].strip()

    start, length = map(
        int, re.findall(r"\d+", "\n".join(lines[1:]))
    )

    start += 100_000_000_000_000

    password = ''.join(
        get_char(seed, start - 1 + i)
        for i in range(length)
    )

    print(password)


if __name__ == "__main__":
    solve()
