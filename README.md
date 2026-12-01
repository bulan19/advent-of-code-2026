# Advent of Code 2026

Mina lösningar till [Advent of Code 2026](https://adventofcode.com/2026) i Python.

## Ny dag

```bash
python new_day.py 1
```

Det skapar `day01/` med:

- `day01.py` – `part1` och `part2` att fylla i
- `test_day01.py` – test mot exemplet i uppgiften
- `input.txt` – klistra in din input här (ignoreras av git)

## Köra

Kör från repots rot, så att den gemensamma modulen `aoc.py` hittas.

```bash
python -m day01.day01            # kör mot day01/input.txt
python -m day01.day01 annan.txt  # valfri inputfil
pytest                           # alla tester
pytest day01                     # en dag
```
