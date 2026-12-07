with open("input.txt") as f:
    operations = [line[1:-1] for line in f.read().split()]

def press(value, operation):
    if operation == "bksp":
        tmp = str(value)
        if len(tmp) == 1:
            tmp = "0"
        else:
            tmp = tmp[0:-1]
        value = int(tmp)
    elif operation == "oct":
        value = int(oct(value)[2:])
    elif operation[0] == "*":
        value = value * int(operation[1:])
    elif operation[0] == "/":
        x = operation.split("/")
        value = value // int(operation[1:])
    elif "->" in operation:
        x, y = operation.split("->")
        tmp = str(value).replace(x, y)
        value = int(tmp)
    else:
        tmp = str(value) + operation
        value = int(tmp)
    return value

seen = {0}
current = [0]

for _ in range(3):
    next_values = []

    for value in current:
        for operation in operations:
            new_value = press(value, operation)
            next_values.append(new_value)
            seen.add(new_value)

    current = next_values

print(sum(seen))


def press2(value, operation):
    old = value

    if operation == "bksp":
        tmp = str(value)
        if len(tmp) == 1:
            tmp = "0"
        else:
            tmp = tmp[0:-1]
        value = int(tmp)
    elif operation == "oct":
        value = int(oct(value)[2:])
    elif operation[0] == "*":
        value = value * int(operation[1:])
    elif operation[0] == "/":
        value = value // int(operation[1:])
    elif "->" in operation:
        x, y = operation.split("->")
        tmp = str(value).replace(x, y)
        value = int(tmp)
    else:
        tmp = str(value) + operation
        value = int(tmp)

    if value > 9999:
        return old
    return value

seen = {0}
current = [0]

while current:
    next_values = []

    for value in current:
        for operation in operations:
            new_value = press2(value, operation)

            if new_value not in seen:
                seen.add(new_value)
                next_values.append(new_value)

    current = next_values

print(sum(seen)) # Second part
