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


def part2(data: str) -> int:
    raise NotImplementedError


if __name__ == "__main__":
    run(__file__, part1, part2)
