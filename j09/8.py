lst = ["ali", "reza", "mohammad"]

lst.insert(1, "saeed")

lst.append("ahmad")

lst.pop()

lst.pop(2)

lst.remove("ali")

lst.clear()

# del lst

for i in range(len(lst)):
    print(i, "->", lst[i])