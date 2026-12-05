from collections import Counter

list = []
with open("inputpuzzle1", "r", encoding="utf-8") as file:
    for line in file:
        list.append(line.strip())


counts = Counter(list)

# print(counts.most_common(3))
print(counts.most_common()[-3:])
