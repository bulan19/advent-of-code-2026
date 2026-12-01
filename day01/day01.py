"""Advent of Code 2026, dag 01: https://adventofcode.com/2026/day/1"""

import sys
from collections import Counter
from math import prod
from pathlib import Path


def parse(data: str) -> list[int]:
    return [int(line) for line in data.split()]


def part1(data: str) -> int:
    counts = Counter(parse(data))
    return prod(id_ for id_, _ in counts.most_common(3))


def part2(data: str) -> int:
    counts = Counter(parse(data))
    least = sorted(counts, key=counts.__getitem__)[:3]
    return prod(least)


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    data = path.read_text()
    print("Del 1:", part1(data))
    print("Del 2:", part2(data))
