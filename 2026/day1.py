from collections import Counter
from pathlib import Path

list = []
input_path = Path(__file__).parent / "inputpuzzle1"
with open(input_path, "r") as file:
    for line in file:
        list.append(line.strip())


counts = Counter(list)

print(counts.most_common(3))
print(counts.most_common()[-3:])
