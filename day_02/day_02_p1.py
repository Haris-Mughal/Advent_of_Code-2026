
colors = "roygbv"
color_index = {color: i for i, color in enumerate(colors)}

with open("day_02/input.txt", "r") as f:
    program = "".join(f.read().split())

position = 0
total_distance = 0

for instruction in program:
    target = color_index[instruction]

    distance = (target - position - 1) % 6 + 1

    total_distance += distance
    position = target

print(total_distance)