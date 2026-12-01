"""Advent of Code 2026, dag {DAY}: https://adventofcode.com/2026/day/{DAY_INT}"""

import sys
from pathlib import Path


def parse(data: str) -> list[str]:
    return data.strip().splitlines()


def part1(data: str) -> int:
    lines = parse(data)
    raise NotImplementedError


def part2(data: str) -> int:
    lines = parse(data)
    raise NotImplementedError


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("input.txt")
    data = path.read_text()
    print("Del 1:", part1(data))
    print("Del 2:", part2(data))
