#!/usr/bin/env python3
# https://adventofcode.com/2026/day/1
import operator
from functools import reduce
from pathlib import Path

FILE = "input.txt"
# FILE = "sample.txt"


def main():
    data = load_input()
    print(f"PART 1: {solve_part_1(data)}")
    print(f"PART 2: {solve_part_2(data)}")


def load_input(file: str = FILE) -> list:
    path = Path(__file__).with_name(file)
    with open(path, "r") as f:
        return [int(line.strip()) for line in f]


def solve_part_1(data: list) -> int:
    counts = {}

    for d in data:
        counts[d] = counts.get(d, 0) + 1

    top = sorted(counts, key=counts.get, reverse=True)[:3]
    return reduce(operator.mul, top)



def solve_part_2(data: list) -> int:
    counts = {}

    for d in data:
        counts[d] = counts.get(d, 0) + 1

    top = sorted(counts, key=counts.get)[:3]
    return reduce(operator.mul, top)


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        exit(0)
