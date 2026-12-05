
from collections import deque


LIMIT = 9999


def apply_button(value, button):
    if button == "oct":
        result = int(oct(value)[2:])

    elif button == "bksp":
        result = value // 10

    elif "->" in button:
        a, b = button.split("->")
        result = int(str(value).replace(a, b))

    elif button.startswith("*"):
        result = value * int(button[1:])

    elif button.startswith("/"):
        result = value // int(button[1:])

    else:
        # Append a number
        if value == 0:
            result = int(button)
        else:
            result = int(str(value) + button)

    return result if result <= LIMIT else value


def solve():
    with open("day_05/input.txt", "r") as f:
        buttons = f.read().replace("[", " ").replace("]", " ").split()

    visited = {0}
    queue = deque([0])

    while queue:
        value = queue.popleft()

        for button in buttons:
            result = apply_button(value, button)

            if result not in visited:
                visited.add(result)
                queue.append(result)

    print(sum(visited))


if __name__ == "__main__":
    solve()
