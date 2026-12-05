
def apply_button(value, button):
    if button == "oct":
        return int(oct(value)[2:])

    if button == "bksp":
        return value // 10

    if "->" in button:
        a, b = button.split("->")
        return int(str(value).replace(a, b))

    if button.startswith("*"):
        return value * int(button[1:])

    if button.startswith("/"):
        return value // int(button[1:])

    # Append a number
    if value == 0:
        return int(button)

    return int(str(value) + button)


def solve():
    with open("day_05/input.txt", "r") as f:
        raw = f.read()

    buttons = raw.replace("[", " ").replace("]", " ").split()

    reachable = {0}
    frontier = {0}

    for _ in range(3):
        next_frontier = set()

        for value in frontier:
            for button in buttons:
                result = apply_button(value, button)

                if result not in reachable:
                    next_frontier.add(result)

        reachable.update(next_frontier)
        frontier = next_frontier

    print(sum(reachable))


if __name__ == "__main__":
    solve()
