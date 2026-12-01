with open("input.txt") as f:
    numbers = [int(n) for n in f.read().split()]

counts = {}

for n in numbers:
    counts[n] = counts.get(n, 0) + 1

ranked = sorted(counts, key=counts.get, reverse=True)

a, b, c = ranked[:3]
print(a * b * c) # First part - IDs that appear most often

x, y, z = ranked[-3:]
print(x * y * z) # Second part - IDs that appear least often
