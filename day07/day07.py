"""Advent of Code 2026, dag 07: https://adventofcode.com/2026/day/7"""

import re
from fractions import Fraction

from aoc import run

Point = tuple[Fraction, Fraction]

AT = re.compile(r"(\w+) is at ([-+]?\d+),([-+]?\d+)")
OFFSET = re.compile(r"(\w+) is ([-+]?\d+),([-+]?\d+) from (\w+)")
BETWEEN = re.compile(r"(\w+) is between (\w+) and (\w+)")

Rule = tuple

def parse(data: str) -> list[Rule]:
    """Regler: ("at", namn, x, y), ("offset", namn, dx, dy, från) eller ("between", namn, a, b).

    Samma plats kan beskrivas av flera regler."""
    rules = []
    for line in data.strip().splitlines():
        if m := AT.fullmatch(line):
            rules.append(("at", m[1], int(m[2]), int(m[3])))
        elif m := OFFSET.fullmatch(line):
            rules.append(("offset", m[1], int(m[2]), int(m[3]), m[4]))
        elif m := BETWEEN.fullmatch(line):
            rules.append(("between", m[1], m[2], m[3]))
        else:
            raise ValueError(f"Okänd rad: {line!r}")
    return rules

def apply(rule: Rule, known: dict[str, Point]) -> Point | None:
    """Platsen regeln ger, eller None om den beror på något okänt."""
    match rule:
        case ("at", _, x, y):
            return Fraction(x), Fraction(y)
        case ("offset", _, dx, dy, src) if src in known:
            sx, sy = known[src]
            return sx + dx, sy + dy
        case ("between", _, a, b) if a in known and b in known:
            (ax, ay), (bx, by) = known[a], known[b]
            return (ax + bx) / 2, (ay + by) / 2
    return None

def locate(rules: list[Rule], target: str) -> Point:
    """Använd reglerna om och om igen tills målet är känt (eller inget nytt går att räkna ut)."""
    known: dict[str, Point] = {}
    pending = list(rules)
    while target not in known:
        still = []
        for rule in pending:
            name = rule[1]
            if name in known:
                continue
            if (point := apply(rule, known)) is not None:
                known[name] = point
            else:
                still.append(rule)
        if len(still) == len(pending):
            raise ValueError(f"{target} går inte att räkna ut")
        pending = still
    return known[target]

def fmt(v: Fraction) -> str:
    return str(v.numerator) if v.denominator == 1 else str(float(v))

def part1(data: str) -> str:
    x, y = locate(parse(data), "SHOVEL")
    return f"{fmt(x)},{fmt(y)}"

def part2(data: str) -> int:
    rules = parse(data)
    raise NotImplementedError

if __name__ == "__main__":
    run(__file__, part1, part2)
