word = input()

counter = 0
# for i in range(len(word)):
#     if word[i] == "a" or word[i] == "e" or word[i] == "i" or word[i] == "o" or word[i] == "u":
#         counter += 1

for i in word:
    if i in ["a", "e", "i", "o", "u"]:
        counter += 1

print(counter)