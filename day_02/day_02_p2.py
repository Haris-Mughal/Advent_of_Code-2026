
colors = "roygbv"

with open("day_02/input.txt", "r") as f:
    program = "".join(f.read().split())

freq = [program.count(c) for c in colors]

position = 0
total_distance = 0

for _ in range(len(program)):
    best_color = -1
    best_distance = -1

    for i in range(6):
        if freq[i] == 0:
            continue

        distance = (i - position - 1) % 6 + 1

        if distance > best_distance:
            best_distance = distance
            best_color = i

    freq[best_color] -= 1
    total_distance += best_distance
    position = best_color

print(total_distance)
