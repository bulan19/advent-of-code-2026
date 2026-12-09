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

def candidates(grid: list[str]) -> dict[tuple[int, int], set[str]]:
    """Möjliga former för varje spårruta: alla sex för '.', annars den givna."""
    cand = {}
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == ".":
                cand[r, c] = set(SHAPES)
            elif ch in SHAPES:
                cand[r, c] = {ch}
    return cand

class Contradiction(Exception):
    pass

def propagate(cand: dict[tuple[int, int], set[str]], queue) -> None:
    """Krymp kandidaterna tills varje kant är konsekvent på båda sidor.

    En kant mellan två rutor är antingen kopplad eller inte, och båda sidor
    måste vara överens. Kanter mot kanten av kortet eller mot ett hinder är
    aldrig kopplade. Ändrar cand på plats; kastar Contradiction om någon ruta
    blir utan möjliga former."""
    queue = list(queue)
    queued = set(queue)
    while queue:
        pos = queue.pop()
        queued.discard(pos)
        r, c = pos
        for d in DIRS:
            nb = (r + d[0], c + d[1])
            if nb in cand:
                back = (-d[0], -d[1])
                allowed = {back in SHAPES[s] for s in cand[nb]}
            else:
                allowed = {False}
            keep = {s for s in cand[pos] if (d in SHAPES[s]) in allowed}
            if not keep:
                raise Contradiction(pos)
            if keep != cand[pos]:
                cand[pos] = keep
                # Grannarna och rutan själv kan behöva krympa igen
                for d2 in DIRS + ((0, 0),):
                    n2 = (r + d2[0], c + d2[1])
                    if n2 in cand and n2 not in queued:
                        queue.append(n2)
                        queued.add(n2)

def deduce(grid: list[str]) -> dict[tuple[int, int], str]:
    """Rutorna som bara kan ha en form enligt de lokala reglerna."""
    cand = candidates(grid)
    propagate(cand, cand)
    return {pos: next(iter(s)) for pos, s in cand.items() if len(s) == 1}

def forbid_subloops(cand: dict[tuple[int, int], set[str]]) -> bool:
    """Regeln om en enda slinga: en kant får inte sluta en kedja av säkra kopplingar
    till en egen slinga, om den inte omfattar alla spårrutor.

    Bygger kedjorna av kanter som alla kandidater på båda sidor använder och
    stryker former som skulle stänga en för liten slinga. Returnerar True om
    något ströks. Kastar Contradiction om en för liten slinga redan är stängd."""
    parent = {pos: pos for pos in cand}
    size = dict.fromkeys(cand, 1)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    # Kanter åt höger och nedåt, så att varje kant ses en gång
    undecided = []
    for pos, shapes in cand.items():
        r, c = pos
        for d in (DOWN, RIGHT):
            nb = (r + d[0], c + d[1])
            if nb not in cand:
                continue
            uses = {d in SHAPES[s] for s in shapes}
            if uses == {True}:
                a, b = find(pos), find(nb)
                if a == b:
                    if size[a] != len(cand):
                        raise Contradiction(pos)
                else:
                    parent[a] = b
                    size[b] += size[a]
            elif uses == {True, False}:
                undecided.append((pos, nb, d))

    changed = []
    for pos, nb, d in undecided:
        root = find(pos)
        if root == find(nb) and size[root] != len(cand):
            back = (-d[0], -d[1])
            cand[pos] = {s for s in cand[pos] if d not in SHAPES[s]}
            cand[nb] = {s for s in cand[nb] if back not in SHAPES[s]}
            if not cand[pos] or not cand[nb]:
                raise Contradiction(pos)
            changed += [pos, nb]
    if changed:
        propagate(cand, changed)
    return bool(changed)

def solve(cand: dict[tuple[int, int], set[str]]) -> dict[tuple[int, int], str] | None:
    """Fyll i alla rutor så att spåren bildar en enda sluten slinga.

    Propagerar så långt det går och gissar sedan på rutan med minst antal
    möjliga former (sökning med återgång)."""
    try:
        propagate(cand, cand)
        while forbid_subloops(cand):
            pass
    except Contradiction:
        return None
    open_cells = [pos for pos, s in cand.items() if len(s) > 1]
    if not open_cells:
        return {pos: next(iter(s)) for pos, s in cand.items()}
    pos = min(open_cells, key=lambda p: len(cand[p]))
    for shape in sorted(cand[pos]):
        trial = {p: set(s) for p, s in cand.items()}
        trial[pos] = {shape}
        result = solve(trial)
        if result is not None:
            return result
    return None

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
    solution = solve(candidates(parse(data)))
    if solution is None:
        raise ValueError("Ingen lösning med en enda slinga")
    return print_time(solution)

if __name__ == "__main__":
    run(__file__, part1, part2)
