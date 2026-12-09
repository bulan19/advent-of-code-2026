"""Advent of Code 2026, dag 09: https://adventofcode.com/2026/day/9"""

from aoc import run

# Riktningar: (drad, dkol)
UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
DIRS = (UP, DOWN, LEFT, RIGHT)

SHAPES = {
    "|": frozenset({UP, DOWN}),
    "-": frozenset({LEFT, RIGHT}),
    "F": frozenset({DOWN, RIGHT}),
    "7": frozenset({DOWN, LEFT}),
    "L": frozenset({UP, RIGHT}),
    "J": frozenset({UP, LEFT}),
}

COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

def parse(data: str) -> list[str]:
    return data.strip().splitlines()

def deduce(grid: list[str]) -> dict[tuple[int, int], str]:
    """Kör villkorspropagering tills inget ändras.

    Varje spårruta har en mängd möjliga former. En kant mellan två rutor är
    antingen kopplad eller inte, och båda sidor måste vara överens. Kanter mot
    kanten av kortet eller mot ett hinder är aldrig kopplade. Returnerar de
    rutor som fått exakt en möjlig form."""
    h, w = len(grid), len(grid[0])
    cand: dict[tuple[int, int], set[str]] = {}
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == ".":
                cand[r, c] = set(SHAPES)
            elif ch in SHAPES:
                cand[r, c] = {ch}

    def edge_values(pos, d) -> set[bool]:
        """Möjliga värden (kopplad eller inte) för kanten från pos i riktning d."""
        return {d in SHAPES[s] for s in cand[pos]}

    queue = list(cand)
    queued = set(queue)
    while queue:
        pos = queue.pop()
        queued.discard(pos)
        r, c = pos
        for d in DIRS:
            nb = (r + d[0], c + d[1])
            if nb in cand:
                allowed = edge_values(nb, (-d[0], -d[1]))
            else:
                allowed = {False}
            keep = {s for s in cand[pos] if (d in SHAPES[s]) in allowed}
            if not keep:
                raise ValueError(f"Motsägelse vid {pos}")
            if keep != cand[pos]:
                cand[pos] = keep
                # Grannarna kan behöva krympa igen
                for d2 in DIRS:
                    n2 = (r + d2[0], c + d2[1])
                    if n2 in cand and n2 not in queued:
                        queue.append(n2)
                        queued.add(n2)
                if pos not in queued:
                    queue.append(pos)
                    queued.add(pos)
    return {pos: next(iter(s)) for pos, s in cand.items() if len(s) == 1}

def print_time(known: dict[tuple[int, int], str]) -> int:
    return sum(COST[s] * (1 + r + 1000 * c) for (r, c), s in known.items())

def render(grid: list[str], known: dict[tuple[int, int], str]) -> str:
    return "\n".join(
        "".join(known.get((r, c), ch) for c, ch in enumerate(row))
        for r, row in enumerate(grid)
    )

def part1(data: str) -> int:
    return print_time(deduce(parse(data)))

def part2(data: str) -> int:
    lines = parse(data)
    raise NotImplementedError

if __name__ == "__main__":
    run(__file__, part1, part2)
