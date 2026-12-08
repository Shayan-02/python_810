numbers = ""

while True:
    num = int(input())
    if num == 0:
        break
    numbers += str(num)

i = len(numbers)
while i >= 0:
    print(numbers[i - 1])
    i -= 1