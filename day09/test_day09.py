import pytest

from day09 import deduce, parse, part1, part2, render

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

EXPECTED_PART2 = None

@pytest.mark.parametrize("board, solved", [(EXAMPLE, EXAMPLE_SOLVED), (LARGE, LARGE_SOLVED)])
def test_deduce(board, solved):
    grid = parse(board)
    assert render(grid, deduce(grid)) == solved

@pytest.mark.parametrize("board, expected", [(EXAMPLE, 290521), (SMALL, 50104), (LARGE, 1853455)])
def test_part1(board, expected):
    assert part1(board) == expected

@pytest.mark.skipif(EXPECTED_PART2 is None, reason="fyll i exempel och förväntat svar")
def test_part2():
    assert part2(EXAMPLE) == EXPECTED_PART2
