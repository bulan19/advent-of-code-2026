import pytest

from day10 import broadcast_step, parse, part1, part2, solve_broadcast, solve_region

EXAMPLE = """\
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""

EXPECTED_PART1 = 48384
EXPECTED_PART2 = 21 * 16 * 34

# Robotarna står i fel ordning i en korridor, men eftersom de är utbytbara
# behöver ingen gå förbi någon annan: 1 + 1 drag.
CORRIDOR = """\
######
#S@@S#
######
"""


def test_regions():
    assert [solve_region(g) for g in parse(EXAMPLE)] == [28, 36, 48]


def test_broadcast_regions():
    assert [solve_broadcast(g) for g in parse(EXAMPLE)] == [21, 16, 34]


def test_broadcast_train():
    # Robotar i led följer efter varandra; den främsta blockeras av väggen.
    grid = ["#####", "#@@.#", "#####"]
    state = ((1, 1), (1, 2))
    assert broadcast_step(grid, state, (0, 1)) == ((1, 2), (1, 3))
    assert broadcast_step(grid, ((1, 2), (1, 3)), (0, 1)) == ((1, 2), (1, 3))


def test_corridor():
    assert solve_region(parse(CORRIDOR)[0]) == 2


@pytest.mark.skipif(EXPECTED_PART1 is None, reason="fyll i exempel och förväntat svar")
def test_part1():
    assert part1(EXAMPLE) == EXPECTED_PART1


@pytest.mark.skipif(EXPECTED_PART2 is None, reason="fyll i exempel och förväntat svar")
def test_part2():
    assert part2(EXAMPLE) == EXPECTED_PART2
