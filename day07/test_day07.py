import pytest

from day07 import parse, part1, part2, solve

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

# Egen: P och Q beror på varandra, så X går bara att räkna ut om
# reglerna löses tillsammans (P = 2,0 och Q = 4,0).
EXAMPLE_PART2 = """\
A is at 0,0
B is at 6,0
P is between A and Q
Q is between P and B
X is +1,+1 from P
SHOVEL is between A and B
"""

@pytest.mark.skipif(EXPECTED_PART1 is None, reason="fyll i exempel och förväntat svar")
def test_part1():
    assert part1(EXAMPLE) == EXPECTED_PART1

def test_part2():
    assert part2(EXAMPLE_PART2) == "3,1"

def test_solve_agrees_with_part1():
    assert solve(parse(EXAMPLE), "SHOVEL") == (10185, 13797)
