COLORS = "roygbv"

def distance(position, target):
    return (target - position - 1) % 6 + 1

def travel(program):
    position = 0
    total = 0

    for color in program:
        target = COLORS.index(color)
        total += distance(position, target)
        position = target

    return total

def rearrange(program):
    remaining = [program.count(color) for color in COLORS]
    position = 0
    rearranged = ""

    for _ in program:
        # Furthest first: same color (6), then the one just behind (5), and so on
        target = max((i for i in range(6) if remaining[i]), key=lambda i: distance(position, i))
        remaining[target] -= 1
        rearranged += COLORS[target]
        position = target

    return rearranged

with open("input.txt") as f:
    program = f.read().strip()

print(travel(program)) # First part - total distance travelled by the robot
print(travel(rearrange(program))) # Second part - distance after rearranging to always move the furthest
