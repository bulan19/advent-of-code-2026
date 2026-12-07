import pytest

from day07 import part1, part2

EXAMPLE = """\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

EXPECTED_PART1 = "10185,13797"
EXPECTED_PART2 = None

@pytest.mark.skipif(EXPECTED_PART1 is None, reason="fyll i exempel och förväntat svar")
def test_part1():
    assert part1(EXAMPLE) == EXPECTED_PART1

@pytest.mark.skipif(EXPECTED_PART2 is None, reason="fyll i exempel och förväntat svar")
def test_part2():
    assert part2(EXAMPLE) == EXPECTED_PART2
