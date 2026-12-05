"""Advent of Code 2026, dag 05: https://adventofcode.com/2026/day/5"""

import re
from collections.abc import Callable

from aoc import run

Button = Callable[[int], int]

def make_button(label: str) -> Button:
    if label == "oct":
        return lambda v: int(f"{v:o}")
    if label == "bksp":
        return lambda v: v // 10
    if label.startswith("*"):
        a = int(label[1:])
        return lambda v: v * a
    if label.startswith("/"):
        a = int(label[1:])
        return lambda v: v // a
    if "->" in label:
        a, b = label.split("->")
        return lambda v: int(str(v).replace(a, b))
    a = int(label)
    return lambda v: int(f"{v}{a}") if v else a

def parse(data: str) -> list[Button]:
    return [make_button(label) for label in re.findall(r"\[([^\]]+)\]", data)]

def reachable(buttons: list[Button], presses: int | None = None, limit: int | None = None) -> set[int]:
    """Alla värden som nås från 0 med högst `presses` knapptryck (None = obegränsat).

    Med `limit` gör en knapp ingenting om den skulle ge ett värde över `limit`.
    """
    def press(v: int, button: Button) -> int:
        new = button(v)
        return v if limit is not None and new > limit else new

    seen = {0}
    frontier = {0}
    steps = 0
    while frontier and (presses is None or steps < presses):
        frontier = {press(v, b) for v in frontier for b in buttons} - seen
        seen |= frontier
        steps += 1
    return seen

def part1(data: str) -> int:
    return sum(reachable(parse(data), 3))

def part2(data: str) -> int:
    return sum(reachable(parse(data), limit=9999))

if __name__ == "__main__":
    run(__file__, part1, part2)
