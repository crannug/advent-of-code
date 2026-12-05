from pathlib import Path

input_path = Path(__file__).parent / "input4"
with open(input_path, "r") as file:
    # codes = file.read().splitlines() part 1
    codes = "".join(file.read().splitlines())  # part 2

# print(f"Total input lines: {len(codes)}")

total_instructions = 0


# take a line and split it into i "columns"
# if all columns in a given split contain the same characters (not counting ?)
# add that number of columns to total instructions
# ?????r????? gets split into one column, all the letters in that column are the same, so one instruction
# ?rv??????? gets split into one column, not all the letters match
# split it into two columns, every second character, then one column is ?v??? and the other is r????:
# each column has only one letter so instructions += 2
def is_number_of_instructions(line, i):
    for columns in range(i):
        letters = {c for c in line[columns::i] if c.isalpha()}
        if (
            not len(letters) <= 1
        ):  # if all the letters in the set for this column are not the same
            return False
    return True


# for line in codes:
#    for i in range(1, len(line) + 1):
#        if is_number_of_instructions(line, i):
#            total_instructions += i
#            break
# part 1

for i in range(1, len(codes) + 1):
    if is_number_of_instructions(codes, i):
        total_instructions += i
        break

print(total_instructions)
