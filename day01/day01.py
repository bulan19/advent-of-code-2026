"""Advent of Code 2026, dag 01: https://adventofcode.com/2026/day/1"""

from collections import Counter
from math import prod

from aoc import run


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
    run(__file__, part1, part2)
