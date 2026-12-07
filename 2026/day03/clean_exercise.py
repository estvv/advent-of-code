with open("input.txt") as f:
    grid = f.read().split()

def is_tree(r, c):
    return 0 <= r < len(grid) and 0 <= c < len(grid[0]) and grid[r][c] == "#"

trees = [(r, c) for r in range(len(grid)) for c in range(len(grid[r])) if is_tree(r, c)]

def count_squares(rotated):
    count = 0

    for r1, c1 in trees:
        for r2, c2 in trees:
            dr, dc = r2 - r1, c2 - c1

            if (dr, dc) == (0, 0) or (not rotated and dr != 0 and dc != 0):
                continue

            # Rotating the side (dr, dc) by 90° gives the offset to the two other corners
            if is_tree(r1 + dc, c1 - dr) and is_tree(r2 + dc, c2 - dr):
                count += 1

    return count // 4 # Each square is found once per side

print(count_squares(rotated=False)) # First part - grid-aligned squares
print(count_squares(rotated=True)) # Second part - rotated squares allowed
