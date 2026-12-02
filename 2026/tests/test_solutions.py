from pathlib import Path
from solutions import day_01, day_02


def read_test_data(filepath):
    path = Path(__file__).parent / filepath

    with open(path, 'r') as f:
        return [line.strip() for line in f.readlines()]


# Day 01
def test_day_01_part_one():
    data = read_test_data("test_day_01/test_01.txt")
    assert day_01.part_one(data) == 186276


def test_day_01_part_two():
    data = read_test_data("test_day_01/test_01.txt")
    assert day_01.part_two(data) == 193050


# Day 02
def test_day_02_part_one():
    data = read_test_data("test_day_02/test_01.txt")
    data1 = read_test_data("test_day_02/test_02.txt")
    data2 = read_test_data("test_day_02/test_03.txt")
    data3 = read_test_data("test_day_02/test_04.txt")

    assert day_02.part_one(data) == 16
    assert day_02.part_one(data1) == 11
    assert day_02.part_one(data2) == 30
    assert day_02.part_one(data3) == 35


def test_day_02_part_two():
    data = read_test_data("test_day_02/test_05.txt")
    data1 = read_test_data("test_day_02/test_06.txt")
    data2 = read_test_data("test_day_02/test_07.txt")
    data3 = read_test_data("test_day_02/test_08.txt")

    assert day_02.part_two(data) == 32
    assert day_02.part_two(data1) == 33
    assert day_02.part_two(data2) == 55
    assert day_02.part_two(data3) == 103
