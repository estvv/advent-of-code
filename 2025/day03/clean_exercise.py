def max_joltage(bank, digits):
    joltage = ""
    start = 0

    for remaining in range(digits - 1, -1, -1):
        zone: str = bank[start:len(bank) - remaining]
        best = max(zone)
        joltage += best
        start += zone.index(best) + 1

    return int(joltage)

with open("input.txt") as f:
    banks = f.read().split()

print(sum(max_joltage(bank, 2) for bank in banks)) # First part - best joltage with 2 batteries per bank
print(sum(max_joltage(bank, 12) for bank in banks)) # Second part - best joltage with 12 batteries per bank
