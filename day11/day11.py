"""Advent of Code 2026, dag 11: https://adventofcode.com/2026/day/11"""

import re

from aoc import run

ITEM = 2026

LINE = re.compile(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?")

# (är_addition, X, villkor eller None, Y)
Instr = tuple[bool, int, str | None, int]


def parse(data: str) -> list[Instr]:
    program = []
    for line in data.strip().splitlines():
        m = LINE.fullmatch(line.strip())
        if not m:
            raise ValueError(f"Okänd instruktion: {line!r}")
        add, sub, op, y = m.groups()
        program.append((add is not None, int(add if add is not None else sub), op, int(y or 0)))
    return program


def execute(program: list[Instr], acc: int) -> int:
    for is_add, x, op, y in program:
        if op == "<" and not acc < y or op == ">" and not acc > y:
            continue
        acc = acc + x if is_add else x - acc
    return acc


def part1(data: str) -> int:
    return execute(parse(data), ITEM)


Interval = tuple[int, int]  # slutna intervall [lo, hi]

INF = float("inf")


def normalize(intervals: list[Interval]) -> list[Interval]:
    """Sortera, släng tomma och slå ihop överlappande/angränsande intervall."""
    out: list[Interval] = []
    for lo, hi in sorted(i for i in intervals if i[0] <= i[1]):
        if out and lo <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))
    return out


def preimage(instr: Instr, target: list[Interval]) -> list[Interval]:
    """Alla acc-värden före instruktionen som hamnar i target efteråt."""
    is_add, x, op, y = instr
    if op == "<":
        run_on, skip_on = (-INF, y - 1), (y, INF)
    elif op == ">":
        run_on, skip_on = (y + 1, INF), (-INF, y)
    else:
        run_on, skip_on = (-INF, INF), (1, 0)
    result = []
    for lo, hi in target:
        # instruktionen körs: acc + x eller x - acc ska ligga i [lo, hi]
        a, b = (lo - x, hi - x) if is_add else (x - hi, x - lo)
        result.append((max(a, run_on[0]), min(b, run_on[1])))
        # instruktionen hoppas över: acc oförändrad
        result.append((max(lo, skip_on[0]), min(hi, skip_on[1])))
    return normalize(result)


def sources(program: list[Instr], item: int) -> list[Interval]:
    """Alla startvärden som ger item, som disjunkta intervall (bakåt genom programmet)."""
    target: list[Interval] = [(item, item)]
    for instr in reversed(program):
        target = preimage(instr, target)
    return target


def part2(data: str) -> int:
    intervals = sources(parse(data), ITEM)
    if any(lo == -INF or hi == INF for lo, hi in intervals):
        raise ValueError("Oändligt många platser")
    return sum(hi - lo + 1 for lo, hi in intervals)


if __name__ == "__main__":
    run(__file__, part1, part2)
