lst1 = input().split()
lst2 = input().split()

counter = 0
for i in range(8):
    if lst1[i] == lst2[i] == "1":
        counter += 1

print(counter)