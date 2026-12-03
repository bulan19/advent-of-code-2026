"""Advent of Code 2026, dag 03: https://adventofcode.com/2026/day/3"""

from aoc import run

def parse(data: str) -> list[int]:
    """Varje rad blir ett heltal där bit c är satt om kolumn c har ett träd."""
    return [
        sum(1 << c for c, ch in enumerate(line) if ch == "#")
        for line in data.strip().splitlines()
    ]

def part1(data: str) -> int:
    rows = parse(data)
    total = 0
    for r, top in enumerate(rows):
        for d in range(1, len(rows) - r):
            both = top & rows[r + d]
            total += (both & (both >> d)).bit_count()
    return total

def trees(data: str) -> set[tuple[int, int]]:
    return {
        (r, c)
        for r, line in enumerate(data.strip().splitlines())
        for c, ch in enumerate(line)
        if ch == "#"
    }

def part2(data: str) -> int:
    """Varje kvadrat hittas fyra gånger, en gång per kant p -> q (vriden åt samma håll)."""
    points = trees(data)
    count = 0
    for r1, c1 in points:
        for r2, c2 in points:
            dr, dc = r2 - r1, c2 - c1
            if (dr or dc) and (r2 - dc, c2 + dr) in points and (r1 - dc, c1 + dr) in points:
                count += 1
    return count // 4

if __name__ == "__main__":
    run(__file__, part1, part2)
