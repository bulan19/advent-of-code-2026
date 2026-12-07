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

class Row:
    """En ekvation sum(k * plats) = (x, y). Regeln ger samma koefficienter för x och y."""

    def __init__(self, coeffs: dict[str, Fraction], x: Fraction, y: Fraction) -> None:
        self.coeffs = {v: c for v, c in coeffs.items() if c}
        self.x = x
        self.y = y

    def eliminate(self, var: str, pivot: "Row") -> None:
        """Ta bort var ur raden med hjälp av pivotraden (där var har koefficient 1)."""
        k = self.coeffs.pop(var, 0)
        if not k:
            return
        for v, c in pivot.coeffs.items():
            if v != var:
                self.coeffs[v] = self.coeffs.get(v, 0) - k * c
                if not self.coeffs[v]:
                    del self.coeffs[v]
        self.x -= k * pivot.x
        self.y -= k * pivot.y

def equation(rule: Rule) -> Row:
    coeffs: dict[str, Fraction] = {}

    def add(name: str, k: int) -> None:
        coeffs[name] = coeffs.get(name, Fraction(0)) + k

    match rule:
        case ("at", name, x, y):
            add(name, 1)
            return Row(coeffs, Fraction(x), Fraction(y))
        case ("offset", name, dx, dy, src):
            add(name, 1)
            add(src, -1)
            return Row(coeffs, Fraction(dx), Fraction(dy))
        case ("between", name, a, b):
            add(name, 2)
            add(a, -1)
            add(b, -1)
            return Row(coeffs, Fraction(0), Fraction(0))
    raise ValueError(rule)

def solve(rules: list[Rule], target: str) -> Point:
    """Lös alla regler tillsammans som ett linjärt ekvationssystem (Gauss-Jordan).

    Behövs när en plats bara bestäms av flera regler tillsammans, inte av
    någon enskild regel i taget."""
    pivots: dict[str, Row] = {}  # pivotvariabel -> rad där den har koefficient 1
    for rule in rules:
        row = equation(rule)
        for var, pivot in pivots.items():
            row.eliminate(var, pivot)
        if not row.coeffs:
            if row.x or row.y:
                raise ValueError(f"Regeln motsäger de andra: {rule}")
            continue
        var, k = next(iter(row.coeffs.items()))
        row = Row({v: c / k for v, c in row.coeffs.items()}, row.x / k, row.y / k)
        for other in pivots.values():
            other.eliminate(var, row)
        pivots[var] = row
    row = pivots.get(target)
    if row is None or set(row.coeffs) != {target}:
        raise ValueError(f"{target} går inte att räkna ut")
    return row.x, row.y

def fmt(v: Fraction) -> str:
    return str(v.numerator) if v.denominator == 1 else str(float(v))

def part1(data: str) -> str:
    x, y = locate(parse(data), "SHOVEL")
    return f"{fmt(x)},{fmt(y)}"

def part2(data: str) -> str:
    x, y = solve(parse(data), "X")
    return f"{fmt(x)},{fmt(y)}"

if __name__ == "__main__":
    run(__file__, part1, part2)
