
def min_instructions(barcode):
    n = len(barcode)

    known = [(i, c) for i, c in enumerate(barcode) if c != '?']

    for k in range(1, n + 1):
        pattern = [None] * k
        valid = True

        for i, color in known:
            pos = i % k

            if pattern[pos] is None:
                pattern[pos] = color
            elif pattern[pos] != color:
                valid = False
                break

        if valid:
            return k

    return n


def main():
    with open("day_04/input.txt", "r") as f:
        barcode = ''.join(f.read().split())

    print(min_instructions(barcode))


if __name__ == "__main__":
    main()
