numbers = []

while True:
    number = int(input())
    if number == 0:
        break
    else:
        numbers.insert(0, number)

# while True:
#     number = int(input())
#     if number == 0:
#         break
#     else:
#         numbers.append(number)


# for i in range((len(numbers) - 1), -1, -1):
#     print(numbers[i])

i = 0
while i < len(numbers):
    print(numbers[i])
    i += 1

# numbers.reverse()
# for i in numbers:
#     print(i)