import pytest

from day08 import extend, letter, part1, part2

EXAMPLE = """\
Seed: abcde
Password start: 60
Password length: 8
"""

EXPECTED_PART1 = "dceacbed"
EXPECTED_PART2 = "edebcaac"

# Strängen efter steg 11 i exemplet.
AFTER_STEP_11 = "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc"

def test_extend():
    assert extend("abcde", len(AFTER_STEP_11)) == AFTER_STEP_11

@pytest.mark.parametrize("seed", ["abcde", "xy", "pqrstuvw"])
def test_letter_matches_extend(seed):
    s = extend(seed, 5000)
    assert "".join(letter(seed, p) for p in range(len(s))) == s

@pytest.mark.skipif(EXPECTED_PART1 is None, reason="fyll i exempel och förväntat svar")
def test_part1():
    assert part1(EXAMPLE) == EXPECTED_PART1

@pytest.mark.skipif(EXPECTED_PART2 is None, reason="fyll i exempel och förväntat svar")
def test_part2():
    assert part2(EXAMPLE) == EXPECTED_PART2
