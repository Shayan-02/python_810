n = input()

floor = 0
for _ in range(len(n)):
    if n[_].lower() == "u":
        floor += 1
    elif n[_].lower() == "d":
        floor -= 1

print(floor)