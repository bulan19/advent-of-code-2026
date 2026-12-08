"""Advent of Code 2026, dag 08: https://adventofcode.com/2026/day/8"""

import re
from math import isqrt

from aoc import run

PARAMS = re.compile(
    r"Seed:\s*(\w+)\s*Password start:\s*(\d+)\s*Password length:\s*(\d+)\s*"
)

def parse(data: str) -> tuple[str, int, int]:
    """(frö, startposition räknat från 1, längd)."""
    m = PARAMS.fullmatch(data.strip())
    if not m:
        raise ValueError(f"Kunde inte tolka inputen: {data!r}")
    return m[1], int(m[2]), int(m[3])

def extend(seed: str, length: int) -> str:
    """Kör algoritmen rakt av tills strängen har minst length bokstäver.
    Enkel men långsam – används i testerna för att kontrollera letter()."""
    s = seed
    n = 1
    while len(s) < length:
        s += s[n - 1 : 2 * n - 1][::-1]
        n += 1
    return s

def letter(seed: str, pos: int) -> str:
    """Bokstaven på plats pos (räknat från 0) utan att bygga strängen.

    Efter steg N är strängen L0 + N(N+1)/2 lång. En plats i det som steg N
    lade till är en kopia av en tidigare plats: steg N kopierar platserna
    N-1 .. 2N-2 baklänges, så den k:te nya bokstaven kommer från 2N-2-k.
    Följ kopiorna bakåt tills vi hamnar i fröet."""
    l0 = len(seed)
    while pos >= l0:
        extra = pos - l0  # plats bland de tillagda bokstäverna
        # Största n med n(n+1)/2 <= extra ger antal hela steg före pos; pos ligger i steg n+1.
        n = (isqrt(8 * extra + 1) - 1) // 2
        step = n + 1
        k = extra - n * (n + 1) // 2  # 0 .. step-1
        pos = 2 * step - 2 - k
    return seed[pos]

def password(seed: str, start: int, length: int) -> str:
    return "".join(letter(seed, p) for p in range(start - 1, start - 1 + length))

def part1(data: str) -> str:
    return password(*parse(data))

PART2_OFFSET = 100_000_000_000_000

def part2(data: str) -> str:
    seed, start, length = parse(data)
    return password(seed, start + PART2_OFFSET, length)

if __name__ == "__main__":
    run(__file__, part1, part2)
