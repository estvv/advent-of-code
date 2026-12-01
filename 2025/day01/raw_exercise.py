with open("input.txt") as f:
    content = [(n[:1], int(n[1:])) for n in f.read().split()]

rotation = 50 # start value
counter = 0

for (direction, value) in content:
    if direction == "L":
        rotation = rotation - value
    else:
        rotation = rotation + value

    rotation = rotation % 100

    if rotation == 0:
        counter += 1

print(counter) # First part - every time we reach 0 at the end of a rotation

rotation = 50 # start value
counter = 0

for (direction, value) in content:
    start = rotation

    if direction == "L":
        rotation = rotation - value
    else:
        rotation = rotation + value

    if rotation > 99 or rotation <= 0:
        counter += abs(rotation) // 100

        if start != 0 and rotation <= 0:
            counter += 1

    rotation = rotation % 100

print(counter) # Second part - every time we reach 0 DURING a rotation
