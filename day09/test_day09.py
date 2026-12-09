import pytest

from day09 import candidates, deduce, parse, part1, part2, render, solve

EXAMPLE = """\
...#..
......
F...F.
L..7..
......
...#..
"""

EXAMPLE_SOLVED = """\
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ"""

SMALL = """\
F-7
|#|
L-J
"""

LARGE = """\
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""

LARGE_SOLVED = """\
F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J"""

EXAMPLE_REPAIRED = """\
F-7#F7
L7|FJ|
FJLJFJ
L7F7L7
FJ|L7|
L-J#LJ"""

LARGE_REPAIRED = """\
F7F-7F7F-7
|||FJ||L7|
||||FJL-J|
|LJLJF---J
L--7#L---7
F--JF-7F7|
|F7#L7||||
|||F7|LJLJ
|||||L---7
LJLJL----J"""

@pytest.mark.parametrize("board, solved", [(EXAMPLE, EXAMPLE_SOLVED), (LARGE, LARGE_SOLVED)])
def test_deduce(board, solved):
    grid = parse(board)
    assert render(grid, deduce(grid)) == solved

@pytest.mark.parametrize("board, expected", [(EXAMPLE, 290521), (SMALL, 50104), (LARGE, 1853455)])
def test_part1(board, expected):
    assert part1(board) == expected

@pytest.mark.parametrize("board, repaired", [(EXAMPLE, EXAMPLE_REPAIRED), (LARGE, LARGE_REPAIRED)])
def test_solve(board, repaired):
    grid = parse(board)
    assert render(grid, solve(candidates(grid))) == repaired

@pytest.mark.parametrize("board, expected", [(EXAMPLE, 662985), (LARGE, 2663193)])
def test_part2(board, expected):
    assert part2(board) == expected
