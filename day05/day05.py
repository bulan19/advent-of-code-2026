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

def reachable(buttons: list[Button], presses: int) -> set[int]:
    """Alla värden som nås med högst `presses` knapptryck från 0."""
    seen = {0}
    frontier = {0}
    for _ in range(presses):
        frontier = {press(v) for v in frontier for press in buttons} - seen
        seen |= frontier
    return seen

def part1(data: str) -> int:
    return sum(reachable(parse(data), 3))

def part2(data: str) -> int:
    raise NotImplementedError

if __name__ == "__main__":
    run(__file__, part1, part2)
