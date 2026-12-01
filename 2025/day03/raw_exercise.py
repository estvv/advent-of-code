with open("input.txt") as f:
    banks = [n for n in f.read().split()]

# print(banks)

total_joltage = 0

for batterie in banks:
    max_joltage = 0

    for i in range(len(batterie)):
        for j in range(i + 1, len(batterie)):
            max_joltage = max(max_joltage, int(batterie[i] + batterie[j]))

    print(max_joltage, " is the max joltage of ", batterie)

    total_joltage += max_joltage

print(total_joltage) # Part one

total_joltage = 0

for batterie in banks:
    joltage = ""
    start = 0

    for step in range(12):
        remaining = 11 - step
        end = len(batterie) - remaining
        zone = batterie[start:end]

        best = max(zone)
        joltage += best
        start = start + zone.index(best) + 1

    max_joltage = int(joltage)

    print(max_joltage, " is the max joltage of ", batterie)

    total_joltage += max_joltage

print(total_joltage) # Part two
