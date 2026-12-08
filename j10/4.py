valid_numbers = []

for i in range(101):
    valid_numbers.append(10**i)

num1 = int(input())
op = input()
num2 = int(input())

if op == "+" or op == "*":
    for i in range(101):
        valid_numbers.append(10**i)
    if num1 in valid_numbers and num2 in valid_numbers:
        if op == "+":
            print(num1 + num2)
        else:
            print(num1 * num2)
