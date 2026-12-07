with open("input.txt") as f:
    robot_program = f.read().strip()

dico = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

position = 0
total_distance = 0

for color in robot_program:
    target = dico[color]
    distance = (target - position) % 6

    if distance == 0:
        distance = 6

    total_distance += distance
    position = target

print(total_distance) # First part

remaining = {color: robot_program.count(color) for color in dico}

position = 0
total_distance = 0

for _ in range(len(robot_program)):
    best_color = None
    best_distance = 0

    for color in dico:
        if remaining[color] == 0:
            continue

        distance = (dico[color] - position) % 6

        if distance == 0:
            distance = 6

        if distance > best_distance:
            best_distance = distance
            best_color = color

    remaining[best_color] -= 1
    total_distance += best_distance
    position = dico[best_color]

print(total_distance) # Second part
