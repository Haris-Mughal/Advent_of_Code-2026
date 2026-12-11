
def solveDay_11(filename="day_11/input.txt"):
    acc = 2026

    with open(filename, "r") as f:
        for line in f:
            p = line.split()
            if not p:
                continue

            if len(p) == 9:
                threshold = int(p[8])

                if p[7] == "<" and acc >= threshold:
                    continue
                if p[7] == ">" and acc <= threshold:
                    continue

            if p[3] == "+":
                acc += int(p[4])
            else:
                acc = int(p[2]) - acc

    print("Part 1:", acc)
    return acc


if __name__ == "__main__":
    solveDay_11()
