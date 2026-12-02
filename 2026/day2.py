from itertools import cycle
from pathlib import Path

COLOURS = 'roygbv'
data = Path(__file__).with_name('input.txt').read_text()

def solve(data) -> int:
    steps = 0
    waypoints = cycle(COLOURS)
    next(waypoints)
    for d in data:
        for i in range(1, len(COLOURS)+1):
            if d == next(waypoints):
                steps += i
                break
    return steps

# Part 1
print(f'Part 1: {solve(data)}')

# Part 2
sorted_data = ''.join(sorted(data, key=(COLOURS[0] + COLOURS[:0:-1]).index))
print(f'Part 2: {solve(sorted_data)}')