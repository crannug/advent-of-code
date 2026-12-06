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
