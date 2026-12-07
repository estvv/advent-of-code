with open("input.txt") as f:
    map = [list(line) for line in f.read().split()]

counter = 0

for i in range(len(map)):
    for j in range(len(map[i])):
        if map[i][j] == '#':
            for k in range(j + 1, len(map[i])):
                if map[i][k] == '#':
                    try:
                        if map[i + (k - j)][k] == '#' and map[i + (k - j)][j] == '#':
                            counter += 1
                    except:
                        pass

print(counter)

def is_tree(r, c):
    return 0 <= r < len(map) and 0 <= c < len(map[0]) and map[r][c] == "#"

trees = [(r, c) for r in range(len(map)) for c in range(len(map[r])) if map[r][c] == "#"]

counter = 0

for (r1, c1) in trees:
    for (r2, c2) in trees:
        if (r1, c1) == (r2, c2):
            continue

        dr = r2 - r1
        dc = c2 - c1

        if is_tree(r1 + dc, c1 - dr) and is_tree(r2 + dc, c2 - dr):
            counter += 1

print(counter // 4)
