lst1 = input().split()
lst2 = []

for i in range(len(lst1)):
    if int(lst1[i]) not in lst2:
        lst2.append(int(lst1[i]))


print(lst1)
print(lst2)