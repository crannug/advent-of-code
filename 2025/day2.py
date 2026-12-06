import re
from pathlib import Path

input_path = Path(__file__).parent / "input2"
with open(input_path, "r") as file:
    ids = "".join(file.read().split()).split(",")


def part1(start, end):
    bad_ids = []
    for n in range(int(start), int(end) + 1):
        s = str(n)
        mid = len(s) // 2
        if s[:mid] == s[mid:]:
            bad_ids.append(n)
    return bad_ids


def part2(n, i):
    s = str(n)
    if len(s) % i != 0:
        return False
    for column in range(i):
        if len(set(s[column::i])) > 1:
            return False
    return True


bad_id_sums = 0
bad_id_sums_part2 = 0
for id in ids:
    check_ids = re.fullmatch(r"(\d+)-(\d+)", id)
    if check_ids:
        first_id, second_id = check_ids.groups()
        bad_ids = part1(first_id, second_id)
        if len(bad_ids) > 0:
            bad_id_sums += sum(bad_ids)
        for n in range(int(first_id), int(second_id) + 1):
            for i in range(1, len(str(n)) // 2 + 1):
                if part2(n, i):
                    bad_id_sums_part2 += n
                    break


print(bad_id_sums)
print(bad_id_sums_part2)
