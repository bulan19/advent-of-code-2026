"""Gemensamma hjälpfunktioner för alla dagar."""

import sys
from collections.abc import Callable
from pathlib import Path


def read_input(day_file: str, name: str = "input.txt") -> str:
    """Läs en inputfil som ligger i samma mapp som dagens lösning."""
    return Path(day_file).with_name(name).read_text()


def run(day_file: str, *parts: Callable[[str], object]) -> None:
    """Kör dagens delar mot input.txt, eller mot filen som anges på kommandoraden."""
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(day_file).with_name("input.txt")
    data = path.read_text()
    for i, part in enumerate(parts, start=1):
        try:
            print(f"Del {i}:", part(data))
        except NotImplementedError:
            print(f"Del {i}: (inte klar)")
