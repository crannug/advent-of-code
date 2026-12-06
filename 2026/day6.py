import re
from collections import defaultdict
from pathlib import Path

input_path = Path(__file__).parent / "input6"
with open(input_path, "r") as file:
    light_grid = file.read().splitlines()

full_grid = defaultdict(set)
for light in light_grid:
    m = re.findall(r"\d+", light)
    lights = [int(n) for n in m]
    node = lights[0]
    connected = lights[1:]
    for c in connected:
        full_grid[node].add(c)
        full_grid[c].add(node)

corners = []
for light in full_grid:
    if len(full_grid[light]) == 2:
        corners.append(light)


# somewhat painfully adapted from day 5
def bfs(corner):
    dist = {corner: 0}
    new = {corner}
    level = 1
    while new:
        connections = set()
        for n in new:
            neighbors = full_grid[n]
            connections |= neighbors
        new = connections - dist.keys()
        dist |= {x: level for x in new}
        level += 1
    return dist


corner_bfs = [bfs(corner) for corner in corners]

[center] = [
    key
    for key in corner_bfs[0]
    if all(c[key] == corner_bfs[0][key] for c in corner_bfs)
]

print(center)

# part 2

from itertools import product


def fun(x, y, d1, d2, d3):
    return (
        abs(47 - x) + abs(30 - y) == d1
        and abs(29 - x) + abs(59 - y) == d2
        and abs(56 - x) + abs(35 - y) == d3
    )


dict1 = bfs(1)
dict2 = bfs(2)
dict3 = bfs(3)


located = {}
for light in full_grid:
    vals = [
        (x, y)
        for x, y in product(range(16, 70), range(19, 71))
        if fun(x, y, dict1[light], dict2[light], dict3[light])
    ]
    if len(vals) == 1:
        located[light] = vals[0]


candidates = [
    (x, y)
    for x, y in product(range(16, 70), range(19, 71))
    if fun(x, y, dict1[2026], dict2[2026], dict3[2026])
]

dist2026 = bfs(2026)

survivors = [
    (x, y)
    for x, y in candidates
    if all(
        dist2026[light] == abs(x - located[light][0]) + abs(y - located[light][1])
        for light in located
    )
]

print(survivors)
