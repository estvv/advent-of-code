def fits(code, size):
    instructions = {}

    for position, color in enumerate(code):
        if color == "?":
            continue

        n = position % size # Instruction that prints this position

        if instructions.setdefault(n, color) != color:
            return False

    return True

def min_instructions(code):
    return next(size for size in range(1, len(code) + 1) if fits(code, size))

with open("input.txt") as f:
    codes = f.read().split()

print(sum(min_instructions(code) for code in codes)) # First part - total instructions to reprint every barcode
print(min_instructions("".join(codes))) # Second part - instructions to reprint the single giant barcode
