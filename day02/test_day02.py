import pytest

from day02 import part1, part2

EXAMPLE = """\
obbvb
"""

EXPECTED_PART1 = 16
EXPECTED_PART2 = None  # del 2 har egna exempel nedan

@pytest.mark.skipif(EXPECTED_PART1 is None, reason="fyll i exempel och förväntat svar")
def test_part1():
    assert part1(EXAMPLE) == EXPECTED_PART1

@pytest.mark.parametrize("program, expected", [
    ("roygbv", 11),
    ("vbgyor", 30),
    ("vvvvvv", 35),
])
def test_part1_more_examples(program, expected):
    assert part1(program) == expected

@pytest.mark.skipif(EXPECTED_PART2 is None, reason="fyll i exempel och förväntat svar")
def test_part2():
    assert part2(EXAMPLE) == EXPECTED_PART2

@pytest.mark.parametrize("program, expected", [
    ("rybryb", 32),
    ("rrbbyy", 32),
    ("vrvbvg", 33),
    ("groovyyoyo", 55),
    ("roygbvroygbvroygbv", 103),
])
def test_part2_more_examples(program, expected):
    assert part2(program) == expected
