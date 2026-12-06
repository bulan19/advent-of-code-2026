"""Advent of Code 2026, dag 06: https://adventofcode.com/2026/day/6"""

from collections import defaultdict, deque

from aoc import run

Graph = dict[str, set[str]]
Point = tuple[int, int]

def parse(data: str) -> Graph:
    graph: Graph = defaultdict(set)
    for line in data.strip().splitlines():
        a, rest = line.strip().split("-")
        for b in rest.split(","):
            graph[a].add(b)
            graph[b].add(a)
    return graph

def bfs(graph: Graph, start: str) -> dict[str, int]:
    dist = {start: 0}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist

def corners(graph: Graph) -> list[str]:
    """Hörnen är de enda lamporna med två grannar."""
    found = [n for n in graph if len(graph[n]) == 2]
    assert len(found) == 4, f"Förväntade 4 hörn, hittade {len(found)}"
    return found

def grid_coords(graph: Graph) -> dict[str, Point]:
    """Lägg ut rutnätet med ett hörn i (0, 0) och ett grannhörn i (0, n-1).

    Från hörnet i (0, 0) är avståndet r + c, från (0, n-1) är det r + (n-1-c).
    """
    a, *rest = corners(graph)
    da = bfs(graph, a)
    side = max(da.values()) // 2
    b = next(c for c in rest if da[c] == side)
    db = bfs(graph, b)
    coords = {}
    for v in graph:
        col = (da[v] - db[v] + side) // 2
        coords[v] = (da[v] - col, col)
    return coords

# Rutnätets 8 symmetrier (rotationer och speglingar) som 2x2-matriser
SYMMETRIES = [
    (1, 0, 0, 1), (0, -1, 1, 0), (-1, 0, 0, -1), (0, 1, -1, 0),
    (1, 0, 0, -1), (-1, 0, 0, 1), (0, 1, 1, 0), (0, -1, -1, 0),
]

def place(data: str, anchors: dict[str, Point], target: str) -> Point:
    """Vrid och flytta rutnätet så att ankarlamporna hamnar rätt, och ge `target`s koordinater."""
    coords = grid_coords(parse(data))
    first, *others = anchors
    for a, b, c, d in SYMMETRIES:
        def at(v: str) -> Point:
            r, col = coords[v]
            return a * r + b * col, c * r + d * col
        x0, y0 = at(first)
        dx, dy = anchors[first][0] - x0, anchors[first][1] - y0
        def moved(v: str) -> Point:
            x, y = at(v)
            return x + dx, y + dy
        if all(moved(k) == anchors[k] for k in others):
            return moved(target)
    raise ValueError("Ingen orientering passar ankarlamporna")

def part1(data: str) -> str:
    graph = parse(data)
    dists = [bfs(graph, c) for c in corners(graph)]
    middle = [n for n in graph if len({d[n] for d in dists}) == 1]
    assert len(middle) == 1, f"Förväntade exakt en mittpunkt, hittade {middle}"
    return middle[0]

ANCHORS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

def part2(data: str) -> str:
    x, y = place(data, ANCHORS, "2026")
    return f"{x},{y}"

if __name__ == "__main__":
    run(__file__, part1, part2)
