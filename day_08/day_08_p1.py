
import re

def solve():
    with open("day_08/input.txt", "r") as f:
        lines = [line.strip() for line in f if line.strip()]

    seed = lines[0].split(":", 1)[-1].strip()
    start, length = map(int, re.findall(r"\d+", "\n".join(lines[1:])))

    target = start + length - 1
    s = bytearray(seed.encode())

    n = 1
    while len(s) < target:
        s.extend(s[n - 1:n - 1 + n][::-1])
        n += 1

    print(s[start - 1:target].decode())


if __name__ == "__main__":
    solve()
