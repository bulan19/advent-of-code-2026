"""Advent of Code 2026, dag 10: https://adventofcode.com/2026/day/10"""

import heapq
from collections import deque
from math import prod

from aoc import run

DIRS = ((-1, 0), (1, 0), (0, -1), (0, 1))

Pos = tuple[int, int]


def parse(data: str) -> list[list[str]]:
    """Dela upp inputen i regioner (block separerade av tomrader)."""
    return [block.splitlines() for block in data.strip().split("\n\n")]


def bfs(grid: list[str], start: Pos) -> dict[Pos, int]:
    """Avstånd från start till alla nåbara rutor, utan hänsyn till andra robotar."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for dr, dc in DIRS:
            n = (r + dr, c + dc)
            if n not in dist and grid[n[0]][n[1]] != "#":
                dist[n] = dist[r, c] + 1
                queue.append(n)
    return dist


def assignment(cost: list[list[float]]) -> float:
    """Minsta kostnad för en perfekt matchning rader -> kolumner (ungersk metod).

    Kräver att antalet rader är högst antalet kolumner.
    """
    n, m = len(cost), len(cost[0])
    INF = float("inf")
    u, v = [0.0] * (n + 1), [0.0] * (m + 1)
    match = [0] * (m + 1)  # match[kolumn] = rad (1-indexerat), 0 = ledig
    for i in range(1, n + 1):
        match[0] = i
        j0 = 0
        minv = [INF] * (m + 1)
        used = [False] * (m + 1)
        way = [0] * (m + 1)
        while match[j0]:
            used[j0] = True
            i0, delta, j1 = match[j0], INF, 0
            for j in range(1, m + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j], way[j] = cur, j0
                    if minv[j] < delta:
                        delta, j1 = minv[j], j
            if delta == INF:
                return INF
            for j in range(m + 1):
                if used[j]:
                    u[match[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
        while j0:
            j1 = way[j0]
            match[j0] = match[j1]
            j0 = j1
    return -v[0]


def solve_region(grid: list[str]) -> int:
    """Minsta antal instruktioner för att få alla robotar i varsitt skydd.

    A* över robotarnas gemensamma positioner. Robotarna är utbytbara, så
    tillståndet är den sorterade tupeln av positioner. Heuristiken är den
    billigaste tilldelningen robot -> skydd med fria kortaste vägar (robotar
    ignorerar varandra). Den är tillåten och konsistent: ett drag ändrar en
    robots avstånd med högst 1, och därmed tilldelningen med högst 1.
    """
    robots, shelters = [], []
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "@":
                robots.append((r, c))
            elif ch == "S":
                shelters.append((r, c))
    shelter_set = set(shelters)
    dists = [bfs(grid, s) for s in shelters]
    INF = float("inf")

    def h(state: tuple[Pos, ...]) -> float:
        return assignment([[d.get(p, INF) for d in dists] for p in state])

    start = tuple(sorted(robots))
    h0 = h(start)
    if h0 == INF:
        raise ValueError("ingen lösning")
    best = {start: 0}
    hcache = {start: h0}
    # Lika f bryts mot lägst h, så att sökningen går på djupet längs fria vägar.
    heap = [(h0, h0, 0, start)]
    while heap:
        _, hs, g, state = heapq.heappop(heap)
        if g > best[state]:
            continue
        if hs == 0 and all(p in shelter_set for p in state):
            return g
        occupied = set(state)
        for i, (r, c) in enumerate(state):
            for dr, dc in DIRS:
                n = (r + dr, c + dc)
                if grid[n[0]][n[1]] == "#" or n in occupied:
                    continue
                nxt = tuple(sorted(state[:i] + (n,) + state[i + 1 :]))
                ng = g + 1
                if ng < best.get(nxt, INF):
                    best[nxt] = ng
                    hn = hcache.get(nxt)
                    if hn is None:
                        hn = hcache[nxt] = h(nxt)
                    if hn < INF:
                        heapq.heappush(heap, (ng + hn, hn, ng, nxt))
    raise ValueError("ingen lösning")


def part1(data: str) -> int:
    return prod(solve_region(grid) for grid in parse(data))


def broadcast_step(grid: list[str], state: tuple[Pos, ...], d: Pos) -> tuple[Pos, ...]:
    """Flytta alla robotar ett steg i riktning d, om de kan.

    Robotarna längst fram i rörelseriktningen flyttas först, så att ett led av
    robotar kan följa efter varandra. En robot som blockeras stannar kvar.
    """
    dr, dc = d
    order = sorted(range(len(state)), key=lambda i: -(state[i][0] * dr + state[i][1] * dc))
    occupied = set(state)
    new = list(state)
    for i in order:
        r, c = state[i]
        t = (r + dr, c + dc)
        if grid[t[0]][t[1]] != "#" and t not in occupied:
            occupied.discard((r, c))
            occupied.add(t)
            new[i] = t
    return tuple(new)


def solve_broadcast(grid: list[str]) -> int:
    """Minsta antal broadcast-instruktioner tills alla robotar står i skydd samtidigt.

    A* över robotarnas gemensamma positioner. Heuristiken är det största
    avståndet från någon robot till närmaste skydd: varje instruktion flyttar
    varje robot högst ett steg, så den överskattar aldrig.
    """
    robots = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "@"]
    shelters = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "S"]
    nearest: dict[Pos, int] = {}
    for s in shelters:
        for p, dist in bfs(grid, s).items():
            if dist < nearest.get(p, 1 << 30):
                nearest[p] = dist

    def h(state: tuple[Pos, ...]) -> int:
        return max(nearest.get(p, 1 << 30) for p in state)

    start = tuple(robots)
    best = {start: 0}
    heap = [(h(start), 0, start)]
    while heap:
        f, g, state = heapq.heappop(heap)
        if g > best[state]:
            continue
        if f == g:  # h == 0: alla står i skydd (och aldrig två på samma ruta)
            return g
        for d in DIRS:
            nxt = broadcast_step(grid, state, d)
            if nxt != state and g + 1 < best.get(nxt, 1 << 30):
                best[nxt] = g + 1
                heapq.heappush(heap, (g + 1 + h(nxt), g + 1, nxt))
    raise ValueError("ingen lösning")


def part2(data: str) -> int:
    return prod(solve_broadcast(grid) for grid in parse(data))


if __name__ == "__main__":
    run(__file__, part1, part2)
