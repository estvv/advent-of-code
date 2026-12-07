with open("input.txt") as f:
    codes = f.read().split()

total = 0

for code in codes:
    for i in range(1, len(code) + 1):
        instructions = {}
        is_ok = True

        for j in range(len(code)):
            if code[j] == "?":
                continue

            n = j % i

            if n in instructions and instructions[n] != code[j]:
                is_ok = False
                break
            else:
                instructions[n] = code[j]

        if is_ok:
            total += i
            break

print(total)

with open("input.txt") as f:
    code = f.read().replace("\n", "")

for i in range(1, len(code) + 1):
    instructions = {}
    is_ok = True

    for j in range(len(code)):
        if code[j] == "?":
            continue

        n = j % i

        if n in instructions and instructions[n] != code[j]:
            is_ok = False
            break
        else:
            instructions[n] = code[j]

    if is_ok:
        print(i)
        break
