from itertools import pairwise
from pathlib import Path

values = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}


input_path = Path(__file__).parent / "inputpuzzle2"
with open(input_path, "r") as file:
    letters = [char for char in file.read() if not char.isspace()]

first_move = values.get(letters[0]) - 1
if first_move <= 0:
    first_move = 6 - abs(first_move)
sum = first_move
for current, next in pairwise(letters):
    n = values.get(next)
    c = values.get(current)
    move_num = n - c
    sum += (move_num - 1) % 6 + 1
    # subtracting 1 before modulo and adding it back later handles the zero case


print(sum)

# all red -> red to violet -> all violets -> violet to blue -> all blues-> etc


maximized_order = "rvbgyo"

letters.sort(key=maximized_order.index)

first_move = values.get(letters[0]) - 1
if first_move <= 0:
    first_move = 6 - abs(first_move)
sum = first_move
for current, next in pairwise(letters):
    n = values.get(next)
    c = values.get(current)
    move_num = n - c
    sum += (move_num - 1) % 6 + 1

print(sum)
