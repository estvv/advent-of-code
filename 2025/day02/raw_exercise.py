with open("input.txt") as f:
    file = f.read().split(",")

    content = []

    for n in file:
        tmp = n.split("-")
        content.append((tmp[0], tmp[1]))


invalids = 0

for (start, end) in content:
    for number in range(int(start), int(end) + 1):
        string_number = str(number)

        if len(string_number) % 2 == 0:
            half = len(string_number) // 2
            left = string_number[:half]
            right = string_number[half:]

            if left == right:
                print(string_number, " is an invalid ID")
                invalids += number

print(invalids) # First part

invalids = 0

for (start, end) in content:
    for number in range(int(start), int(end) + 1):
        string_number = str(number)

        for k in range(1, len(string_number) // 2 + 1):
            if len(string_number) % k == 0:
                piece = string_number[:k]
                repeats = len(string_number) // k

                if piece * repeats == string_number:
                    print(string_number, " is an invalid ID")
                    invalids += number
                    break

print(invalids) # Second part
