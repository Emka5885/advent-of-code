from pathlib import Path
from solutions import day_01


def read_test_data(filename):
    path = Path(__file__).parent / filename

    with open(path, 'r') as f:
        return [line.strip() for line in f.readlines()]


# Day 01
def test_day_01_part_one():
    data = read_test_data("test_day_01.txt")
    assert day_01.part_one(data) == 186276


def test_day_01_part_two():
    data = read_test_data("test_day_01.txt")
    assert day_01.part_two(data) == 193050