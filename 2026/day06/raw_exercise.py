connexions: dict[int, list[int]] = {}

with open("input.txt") as f:
    lines = f.read().split()
    for line in lines:
        light, neighbors = line.split("-")
        light = int(light)
        neighbors = [int(n) for n in neighbors.split(",")]

        if light not in connexions.keys():
            connexions[light] = neighbors
        else:
            connexions[light].extend(neighbors)

        for n in neighbors:
            if n not in connexions.keys():
                connexions[n] = [light]
            else:
                connexions[n].append(light)

angles = []

for (key, value) in connexions.items():
    if len(value) == 2:
        angles.append(key)

def distances_from(start):
    distances = {start: 0}
    queue = [start]

    while queue:
        light = queue.pop(0)

        for neighbor in connexions[light]:
            if neighbor not in distances:
                distances[neighbor] = distances[light] + 1
                queue.append(neighbor)

    return distances

dist_a = distances_from(angles[0])
dist_b = distances_from(angles[1])
dist_c = distances_from(angles[2])
dist_d = distances_from(angles[3])

for light in connexions:
    if len({dist_a[light], dist_b[light], dist_c[light], dist_d[light]}) == 1:
        print(light) # part 1
        break


