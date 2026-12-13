"""Advent of Code 2026, dag 12: https://adventofcode.com/2026/day/12

Kartan är självlik: ett block på nivå L är ett rutnät av block på nivå L-1,
och nivå 0 är rummen i vardagsläge. Rutnäten är kvadratiska med udda sida
(5 i exemplet, 19 i inputen). Varje block har en mittdörr på varje sida,
och mittdörrarna hos två grannblock ligger alltid mitt emot varandra. Därför
räcker det att för varje rumstyp och nivå hålla reda på:

- avståndet mellan blockets fyra mittdörrar,
- avståndet från valfri öppning på västra kanten till varje mittdörr,
- avståndet från varje mittdörr till valfri öppning på östra kanten,
- kortaste vägen från västra kanten till östra kanten.

Nästa nivå räknas fram med Dijkstra över barnblocken med fyra dörrar
vardera. Svaret stämmer med brute force över hela kartan på de lägsta nivåerna.
"""

import heapq
import re
from collections import deque

from aoc import run

INF = float("inf")
N, E, S, W = range(4)
# Steg ut genom en dörr: (dr, dc, dörren man kommer in genom hos grannen).
EXIT = {N: (-1, 0, S), E: (0, 1, W), S: (1, 0, N), W: (0, -1, E)}

Rooms = dict[str, tuple[list[str], list[str]]]


def parse(data: str) -> Rooms:
    """Rumsnamn -> (rekursivt rutnät, vardagsrutnät)."""
    rooms = {}
    blocks = [b.split() for b in data.strip().split("\n\n") if b.strip()]
    for i in range(0, len(blocks), 3):
        name = re.fullmatch(r'Room "(.)":', " ".join(blocks[i])).group(1)
        rooms[name] = (blocks[i + 1], blocks[i + 2])
    return rooms


def doors(size: int) -> list[tuple[int, int]]:
    """Dörrens position i ett kvadratiskt rutnät, per sida (N, E, S, W)."""
    mid = size // 2
    return [(0, mid), (mid, size - 1), (size - 1, mid), (mid, 0)]


def door_distances(grid: list[str]) -> list[list[float]]:
    """BFS inne i ett vardagsrum: avstånd mellan dess fyra dörrar."""
    size = len(grid)
    door_pos = doors(size)
    result = []
    for start in door_pos:
        dist = {start: 0}
        queue = deque([start])
        while queue:
            r, c = queue.popleft()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < size and 0 <= nc < size and grid[nr][nc] == "." and (nr, nc) not in dist:
                    dist[nr, nc] = dist[r, c] + 1
                    queue.append((nr, nc))
        result.append([dist.get(door, INF) for door in door_pos])
    return result


def shortest_path(rooms: Rooms, expansions: int, start: str = "T") -> int:
    size = len(rooms[start][0])
    door_pos = doors(size)
    # Nivå 0: rummen i vardagsläge, där varje sida bara har en öppning.
    mid = {k: door_distances(mundane) for k, (_, mundane) in rooms.items()}
    from_west = {k: mid[k][W][:] for k in rooms}
    to_east = {k: [mid[k][a][E] for a in range(4)] for k in rooms}
    across = {k: mid[k][W][E] for k in rooms}

    # Startrummets rekursiva rutnät med rum i vardagsläge är nivå 1.
    for _ in range(expansions + 1):
        new_mid, new_from_west, new_to_east, new_across = {}, {}, {}, {}
        for k, (grid, _) in rooms.items():

            def dijkstra(sources):
                dist = {}
                queue = list(sources)
                heapq.heapify(queue)
                while queue:
                    d, r, c, s = heapq.heappop(queue)
                    if (r, c, s) in dist:
                        continue
                    dist[r, c, s] = d
                    inner = mid[grid[r][c]][s]
                    for t in range(4):
                        if inner[t] < INF and (r, c, t) not in dist:
                            heapq.heappush(queue, (d + inner[t], r, c, t))
                    dr, dc, t = EXIT[s]
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < size and 0 <= nc < size and (nr, nc, t) not in dist:
                        heapq.heappush(queue, (d + 1, nr, nc, t))
                return dist

            def mid_doors(dist):
                return [dist.get((*door_pos[b], b), INF) for b in range(4)]

            def east_edge(dist):
                return min(
                    dist.get((r, size - 1, s), INF) + to_east[grid[r][size - 1]][s]
                    for r in range(size)
                    for s in range(4)
                )

            new_mid[k], new_to_east[k] = [], []
            for a in range(4):
                dist = dijkstra([(0, *door_pos[a], a)])
                new_mid[k].append(mid_doors(dist))
                new_to_east[k].append(east_edge(dist))

            dist = dijkstra(
                (d, r, 0, s)
                for r in range(size)
                for s, d in enumerate(from_west[grid[r][0]])
                if d < INF
            )
            new_from_west[k] = mid_doors(dist)
            new_across[k] = east_edge(dist)
        mid, from_west, to_east, across = new_mid, new_from_west, new_to_east, new_across

    return across[start]


def part1(data: str, expansions: int = 8) -> int:
    return shortest_path(parse(data), expansions)


def part2(data: str) -> int:
    raise NotImplementedError


if __name__ == "__main__":
    run(__file__, part1, part2)
