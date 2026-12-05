from itertools import combinations
from pathlib import Path

input_path = Path(__file__).parent / "inputpuzzle3"
with open(input_path, "r") as file:
    forest = file.read().splitlines()


trees = {
    (r, c) for r, row in enumerate(forest) for c, char in enumerate(row) if char == "#"
}


boxes = 0
for i in range(1, len(forest)):
    for x, y in trees:
        check = (x + i, y + i)
        if check in trees and (x, y + i) in trees and (x + i, y) in trees:
            boxes += 1

print(boxes)

boxes_diag = 0

for r1, c1 in trees:
    for r2, c2 in trees:
        if (r1, c1) == (r2, c2):
            continue
        dr = r2 - r1
        dc = c2 - c1
        t3 = (r1 + dc, c1 - dr)
        r3, c3 = t3
        t4 = (r3 + dr, c3 + dc)
        if t3 in trees and t4 in trees:
            boxes_diag += 1
boxes_diag //= 4
print(boxes_diag)


boxes_diag = 0

for t1, t2 in combinations(trees, 2):
    r1, c1 = t1
    r2, c2 = t2
    dr = r2 - r1
    dc = c2 - c1
    t3 = (r1 + dc, c1 - dr)
    r3, c3 = t3
    t4 = (r3 + dr, c3 + dc)
    if t3 in trees and t4 in trees:
        boxes_diag += 1
boxes_diag //= 2
print(boxes_diag)

boxes_diag = 0

for (r1, c1), (r2, c2) in combinations(sorted(trees), 2):
    if c2 <= c1:
        continue
    dr, dc = r2 - r1, c2 - c1
    if dr < 0 or dc <= 0:
        continue
    if (r1 + dc, c1 - dr) in trees and (r2 + dc, c2 - dr) in trees:
        boxes_diag += 1
print(boxes_diag)

# i dont remember which of these was right...
