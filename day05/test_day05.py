import pytest

from day05 import make_button, part1, part2, reachable, parse

EXAMPLE = "[9] [*9] [/2] [1->9] [oct] [bksp]\n"

@pytest.mark.parametrize(
    "label, before, after",
    [
        ("3", 0, 3), ("3", 3, 33),
        ("*11", 0, 0), ("*11", 123, 1353),
        ("/7", 118, 16), ("/7", 16, 2),
        ("1->8", 101, 808), ("0->8", 0, 8),
        ("oct", 123, 173), ("oct", 173, 255),
        ("bksp", 26, 2), ("bksp", 2, 0), ("bksp", 0, 0),
    ],
)
def test_buttons(label, before, after):
    assert make_button(label)(before) == after

def test_reachable():
    assert sorted(reachable(parse(EXAMPLE), 3)) == [
        0, 1, 2, 4, 5, 8, 9, 11, 13, 36, 40, 49, 81, 89, 99,
        119, 121, 143, 729, 819, 891, 999,
    ]

def test_part1():
    assert part1(EXAMPLE) == 4268

def test_part2():
    assert part2(EXAMPLE) == 35332647
