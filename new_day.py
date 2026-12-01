"""Skapa en ny dagsmapp från mallen: python new_day.py 1"""

import sys
from pathlib import Path

ROOT = Path(__file__).parent
TEMPLATE = ROOT / "template"


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        sys.exit("Användning: python new_day.py <dag>")
    day_int = int(sys.argv[1])
    day = f"{day_int:02d}"
    target = ROOT / f"day{day}"
    if target.exists():
        sys.exit(f"{target.name} finns redan")
    target.mkdir()
    for src in TEMPLATE.iterdir():
        text = src.read_text().replace("{DAY_INT}", str(day_int)).replace("{DAY}", day)
        (target / src.name.replace("XX", day)).write_text(text)
    (target / "input.txt").touch()
    print(f"Skapade {target.name}/ – klistra in din input i {target.name}/input.txt")


if __name__ == "__main__":
    main()
