"""Advent of Code 2026, dag 02: https://adventofcode.com/2026/day/2"""

from collections import Counter
from aoc import run

COLORS = "roygbv"

def parse(data: str) -> str:
    return "".join(data.split())

def distance(position: int, target: int) -> int:
    # Alltid framåt, minst 1 steg: samma färg ger ett helt varv (6).
    return (target - position - 1) % len(COLORS) + 1

def part1(data: str) -> int:
    position = COLORS.index("r")
    total = 0
    for color in parse(data):
        target = COLORS.index(color)
        total += distance(position, target)
        position = target
    return total

def part2(data: str) -> int:
    remaining = Counter(COLORS.index(color) for color in parse(data))
    position = COLORS.index("r")
    total = 0
    for _ in range(remaining.total()):
        # Välj den kvarvarande färg som ger längst förflyttning.
        target = max(
            (color for color, count in remaining.items() if count),
            key=lambda color: distance(position, color),
        )
        remaining[target] -= 1
        total += distance(position, target)
        position = target
    return total

if __name__ == "__main__":
    run(__file__, part1, part2)
