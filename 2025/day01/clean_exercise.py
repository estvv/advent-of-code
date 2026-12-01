with open("input.txt") as f:
    moves = [(-1 if n[0] == "L" else 1) * int(n[1:]) for n in f.read().split()]

position = 50
stops_on_zero = 0
passes_on_zero = 0

for move in moves:
    start = position
    position += move

    if position > 99:
        passes_on_zero += position // 100
    elif position <= 0:
        passes_on_zero += -position // 100 + (start != 0)

    position %= 100
    stops_on_zero += position == 0

print(stops_on_zero) # First part - every time we reach 0 at the end of a rotation
print(passes_on_zero) # Second part - every time we reach 0 DURING a rotation
