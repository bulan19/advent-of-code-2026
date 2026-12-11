import pytest

from day11 import ITEM, execute, parse, part1, part2, sources

EXAMPLE = """\
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""

EXPECTED_PART1 = 3545
EXPECTED_PART2 = 40


def test_instructions():
    assert execute(parse("acc = acc + -3\nacc = 93 - acc"), 11) == 85
    prog = parse("acc = acc + 10 if acc < 100")
    assert execute(prog, 90) == 100
    assert execute(prog, 100) == 100


@pytest.mark.skipif(EXPECTED_PART1 is None, reason="fyll i exempel och förväntat svar")
def test_part1():
    assert part1(EXAMPLE) == EXPECTED_PART1


@pytest.mark.skipif(EXPECTED_PART2 is None, reason="fyll i exempel och förväntat svar")
def test_part2():
    assert part2(EXAMPLE) == EXPECTED_PART2


def test_sources_match_brute_force():
    prog = parse(EXAMPLE)
    found = {v for lo, hi in sources(prog, ITEM) for v in range(lo, hi + 1)}
    brute = {v for v in range(-10000, 10000) if execute(prog, v) == ITEM}
    assert found == brute
