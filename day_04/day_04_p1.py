
def min_instructions(barcode):
    n = len(barcode)

    for k in range(1, n + 1):
        pattern = [None] * k
        valid = True

        for i, color in enumerate(barcode):
            if color == '?':
                continue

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
        barcodes = (line.strip() for line in f if line.strip())

        total = sum(min_instructions(b) for b in barcodes)

    print(total)


if __name__ == "__main__":
    main()
