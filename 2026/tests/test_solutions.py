from pathlib import Path
from solutions import day_01, day_02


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


# Day 02
def test_day_02_part_one():
    data = read_test_data("test_day_02.txt")
    data1 = read_test_data("test_day_02_1.txt")
    data2 = read_test_data("test_day_02_2.txt")
    data3 = read_test_data("test_day_02_3.txt")

    assert day_02.part_one(data) == 16
    assert day_02.part_one(data1) == 11
    assert day_02.part_one(data2) == 30
    assert day_02.part_one(data3) == 35
