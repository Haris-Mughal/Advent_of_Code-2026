
def merge_intervals(intervals):
    if not intervals:
        return []

    intervals.sort()
    merged = [list(intervals[0])]

    for lo, hi in intervals[1:]:
        last = merged[-1]

        if lo <= last[1] + 1:
            last[1] = max(last[1], hi)
        else:
            merged.append([lo, hi])

    return [(lo, hi) for lo, hi in merged]


def solveDay_11(filename="day_11/input.txt"):
    instructions = []

    with open(filename, "r") as f:
        for line in f:
            p = line.split()
            if not p:
                continue

            if p[3] == "+":
                op = "+"
                value = int(p[4])
            else:
                op = "-"
                value = int(p[2])

            condition = p[7] if len(p) == 9 else None
            threshold = int(p[8]) if condition else None

            instructions.append(
                (op, value, condition, threshold)
            )

    intervals = [(2026, 2026)]

    for op, value, condition, threshold in reversed(instructions):
        new_intervals = []

        for a, b in intervals:

            if condition == "<":
                lo = max(a, threshold)
                if lo <= b:
                    new_intervals.append((lo, b))

            elif condition == ">":
                hi = min(b, threshold)
                if a <= hi:
                    new_intervals.append((a, hi))

            if op == "+":
                lo = a - value
                hi = b - value
            else:
                lo = value - b
                hi = value - a

            if condition == "<":
                hi = min(hi, threshold - 1)

            elif condition == ">":
                lo = max(lo, threshold + 1)

            if lo <= hi:
                new_intervals.append((lo, hi))

        intervals = merge_intervals(new_intervals)

    answer = sum(hi - lo + 1 for lo, hi in intervals)

    print("Part 2:", answer)
    return answer


if __name__ == "__main__":
    solveDay_11()
