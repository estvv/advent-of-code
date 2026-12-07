def press(value, button):
    if button == "bksp":
        return value // 10
    if button == "oct":
        return int(oct(value)[2:])
    if button[0] == "*":
        return value * int(button[1:])
    if button[0] == "/":
        return value // int(button[1:])
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))
    return int(str(value) + button)

def reachable(buttons, max_presses=None, max_value=None):
    seen = {0}
    current = {0}
    presses = 0

    while current and presses != max_presses:
        next_values = set()

        for value in current:
            for button in buttons:
                new_value = press(value, button)

                if max_value is not None and new_value > max_value:
                    continue # Screen limit reached: the button does nothing

                if new_value not in seen:
                    seen.add(new_value)
                    next_values.add(new_value)

        current = next_values
        presses += 1

    return seen

with open("input.txt") as f:
    buttons = [button[1:-1] for button in f.read().split()]

print(sum(reachable(buttons, max_presses=3))) # First part - numbers reachable in at most three presses
print(sum(reachable(buttons, max_value=9999))) # Second part - any number of presses on a four-digit screen
