def is_repeated_twice(s):
    half = len(s) // 2
    return s[:half] == s[half:]

def is_repeated(s):
    return any(s[:k] * (len(s) // k) == s for k in range(1, len(s) // 2 + 1) if len(s) % k == 0)

with open("input.txt") as f:
    ranges = [tuple(map(int, r.split("-"))) for r in f.read().split(",")]

twice_sum = 0
repeated_sum = 0

for start, end in ranges:
    for number in range(start, end + 1):
        s = str(number)

        if is_repeated_twice(s):
            twice_sum += number
        if is_repeated(s):
            repeated_sum += number

print(twice_sum) # First part - IDs made of a sequence repeated exactly twice
print(repeated_sum) # Second part - IDs made of a sequence repeated at least twice
