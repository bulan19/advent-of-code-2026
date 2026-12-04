"""Advent of Code 2026, dag 04: https://adventofcode.com/2026/day/4"""

from aoc import run

def parse(data: str) -> list[str]:
    return data.strip().splitlines()

def min_period(code: str) -> int:
    """Kortaste p där alla kända färger med samma position mod p är lika ('?' matchar allt)."""
    for p in range(1, len(code) + 1):
        if all(
            len({c for c in code[r::p] if c != "?"}) <= 1
            for r in range(p)
        ):
            return p
    return len(code)

def part1(data: str) -> int:
    return sum(min_period(line) for line in parse(data))

def part2(data: str) -> int:
    return min_period("".join(parse(data)))

if __name__ == "__main__":
    run(__file__, part1, part2)
