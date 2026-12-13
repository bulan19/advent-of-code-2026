import pytest

from day12 import part1, part2

EXAMPLE = """\
Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
"""

EXPECTED_PART1 = 19472200
EXPECTED_PART2 = None


@pytest.mark.parametrize(
    "expansions, expected",
    [(0, 40), (1, 222), (2, 1168), (3, 6006), (8, EXPECTED_PART1)],
)
def test_part1(expansions, expected):
    # Nivå 1–3 är kontrollerade med brute force över hela kartan.
    assert part1(EXAMPLE, expansions) == expected


@pytest.mark.skipif(EXPECTED_PART2 is None, reason="fyll i exempel och förväntat svar")
def test_part2():
    assert part2(EXAMPLE) == EXPECTED_PART2
