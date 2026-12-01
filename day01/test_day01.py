import pytest

from day01 import part1, part2

EXAMPLE = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

EXPECTED_PART1 = 186276
EXPECTED_PART2 = 193050


@pytest.mark.skipif(EXPECTED_PART1 is None, reason="fyll i exempel och förväntat svar")
def test_part1():
    assert part1(EXAMPLE) == EXPECTED_PART1


@pytest.mark.skipif(EXPECTED_PART2 is None, reason="fyll i exempel och förväntat svar")
def test_part2():
    assert part2(EXAMPLE) == EXPECTED_PART2
