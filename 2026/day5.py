import re
import time
from itertools import product
from pathlib import Path

input_path = Path(__file__).parent / "input4"
with open(input_path, "r") as file:
    raw_buttons = file.read()

raw_buttons = re.findall(r"\[(.*?)\]", raw_buttons)
print(f"buttons: {raw_buttons}")


def times_n(num, n):
    return num * n


def div_n(num, n):
    return num // n


def bksp(num):
    return num // 10


def i_to_n(num, i, n):
    digits = list(str(num))
    for d in range(len(digits)):
        if digits[d] == str(i):
            digits[d] = str(n)
    return int("".join(digits))


def press_n(num, n):
    return num * 10 + n


def octal(num):
    return int(format(num, "o"))


def parse(button):
    m_mul = re.fullmatch(r"\*(\d)", button)
    if m_mul:
        return ("mul", int(m_mul.group(1)))
    m_div = re.fullmatch(r"/(\d)", button)
    if m_div:
        return ("div", int(m_div.group(1)))
    m_n = re.fullmatch(r"(\d)", button)
    if m_n:
        return ("num", int(m_n.group(1)))
    m_cd = re.fullmatch(r"(\d)->(\d)", button)
    if m_cd:
        return ("cd", int(m_cd.group(1)), int(m_cd.group(2)))
    if button == "oct":
        return ("oct",)
    if button == "bksp":
        return ("bksp",)


def apply(num, button):
    func = button[0]
    if func == "mul":
        return times_n(num, button[1])
    if func == "div":
        return div_n(num, button[1])
    if func == "num":
        return press_n(num, button[1])
    if func == "cd":
        return i_to_n(num, button[1], button[2])
    if func == "oct":
        return octal(num)
    if func == "bksp":
        return bksp(num)


# process buttons
buttons_parsed = [parse(b) for b in raw_buttons]
print(f"all buttons: {buttons_parsed}")

start = time.perf_counter()
outcomes = set()
for i in range(1, 4):
    for combo in product(buttons_parsed, repeat=i):
        num = 0
        for b in combo:
            num = apply(num, b)
        outcomes.add(num)


print(f"sum of all up to 3 button combos: {sum(outcomes)}")
print(f"part 1: {time.perf_counter() - start:.4f}s")

# part 2

start = time.perf_counter()
seen = {0}
new = {0}

while new:
    collection = set()
    for s in new:
        num = {w for b in buttons_parsed if (w := apply(s, b)) <= 9999}
        collection |= num
    new = collection - seen
    seen |= new

print(f"part 2 sum: {sum(seen)}")
print(f"part 2: {time.perf_counter() - start:.4f}s")


def reachable(buttons, max_presses=None, limit=None):
    seen = {0}
    new = {0}
    presses = 0
    while new and (max_presses is None or presses < max_presses):
        collection = set()
        for s in new:
            num = {
                w
                for b in buttons
                if (w := apply(s, b)) is not None and (limit is None or w <= limit)
            }
            collection |= num
        new = collection - seen
        seen |= new
        presses += 1
    return seen


def part1_product(buttons):
    outcomes = set()
    for i in range(1, 4):
        for combo in product(buttons, repeat=i):
            num = 0
            for b in combo:
                num = apply(num, b)
            outcomes.add(num)
    return sum(outcomes)


tests = [
    ("part 1 (product)", lambda: part1_product(buttons_parsed)),
    ("part 1 (BFS)", lambda: sum(reachable(buttons_parsed, max_presses=3))),
    ("part 2 (BFS)", lambda: sum(reachable(buttons_parsed, limit=9999))),
]

for name, fn in tests:
    start = time.perf_counter()
    answer = fn()
    elapsed = (time.perf_counter() - start) * 1000
    print(f"{name}: {answer} ({elapsed:.2f} ms)")
