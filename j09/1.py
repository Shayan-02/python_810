lst = ["ali", "reza", "mohammad", 10, 20, 30, "sara", True, "ahmad", 5.5]

# for _ in range(len(lst)):
#     print(lst[_])

valid = [int, float]

for _ in lst:
    if type(_) in valid:
        print(_)