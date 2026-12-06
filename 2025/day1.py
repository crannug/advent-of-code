from pathlib import Path

input_path = Path(__file__).parent / "input1"
with open(input_path, "r") as file:
    turns = file.read().splitlines()
current_pos = 50


def move(direction, clicks):
    if direction == "R":
        return (current_pos + int(clicks)) % 100
    else:
        return (current_pos - int(clicks)) % 100


times_on_zero = 0
for turn in turns:
    current_pos = move(turn[0], turn[1:])
    if current_pos == 0:
        times_on_zero += 1

print(f"times on zero: {times_on_zero}")

# part 2

current_pos = 50

times_on_zero = 0


for turn in turns:
    times_on_zero += (
        (current_pos + int(turn[1:])) // 100
        if turn[0] == "R"
        else ((100 - current_pos) % 100 + int(turn[1:])) // 100
    )
    current_pos = move(turn[0], turn[1:])

print(f"final position {current_pos}")
print(f"times passing or landing on zero: {times_on_zero}")
