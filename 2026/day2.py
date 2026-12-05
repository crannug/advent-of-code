from itertools import pairwise

values = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}

# r o -> o - r -> 1
# r r -> r - r -> 0 (treat as 6)
# o r - r - o -> -1 (treat as 5)
# v r - r - v -> 1 - 6 -> -5 (treat as 1)
# acceptable numbers range from - -5 to 5
# if negative or 0, find distance from -6 to find step numbers

# -6 -5 -> abs(6) - abs (5) -> abs(6) - abs(dest - origin)


with open("inputpuzzle2", "r", encoding="utf-8") as file:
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
    # 0 mod n = 0, -1 mod n + 1 = n
    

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
