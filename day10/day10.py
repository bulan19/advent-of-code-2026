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


def part2(data: str) -> int:
    raise NotImplementedError


if __name__ == "__main__":
    run(__file__, part1, part2)
