from collections import Counter
from math import prod

def solve():
    with open("day_01/input.txt", "r") as f:
        ids = list(map(int, f.read().split()))

    frequency = Counter(ids)
    top_three = frequency.most_common(3)
    answer = prod(id for id, count in top_three)

    print(answer)

if __name__ == "__main__":
    solve()