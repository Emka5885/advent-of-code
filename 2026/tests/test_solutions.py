from pathlib import Path
from solutions import day_01, day_02, day_03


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


# Day 03
def test_day_03_part_one():
    data = read_test_data("test_day_03/test_01.txt")
    data1 = read_test_data("test_day_03/test_02.txt")
    data2 = read_test_data("test_day_03/test_03.txt")
    data3 = read_test_data("test_day_03/test_04.txt")
    data4 = read_test_data("test_day_03/test_05.txt")
    data5 = read_test_data("test_day_03/test_06.txt")
    data6 = read_test_data("test_day_03/test_07.txt")
    data7 = read_test_data("test_day_03/test_08.txt")
    data8 = read_test_data("test_day_03/test_09.txt")
    data9 = read_test_data("test_day_03/test_10.txt")

    assert day_03.part_one(data) == 1
    assert day_03.part_one(data1) == 1
    assert day_03.part_one(data2) == 1
    assert day_03.part_one(data3) == 1
    assert day_03.part_one(data4) == 2
    assert day_03.part_one(data5) == 2
    assert day_03.part_one(data6) == 2
    assert day_03.part_one(data7) == 2
    assert day_03.part_one(data8) == 5
    assert day_03.part_one(data9) == 30


def test_day_03_part_two():
    data = read_test_data("test_day_03/test_01.txt")
    data1 = read_test_data("test_day_03/test_11.txt")
    data2 = read_test_data("test_day_03/test_12.txt")
    data3 = read_test_data("test_day_03/test_13.txt")
    data4 = read_test_data("test_day_03/test_14.txt")
    data5 = read_test_data("test_day_03/test_15.txt")
    data6 = read_test_data("test_day_03/test_16.txt")
    data7 = read_test_data("test_day_03/test_17.txt")

    assert day_03.part_two(data) == 1
    assert day_03.part_two(data1) == 1
    assert day_03.part_two(data2) == 1
    assert day_03.part_two(data3) == 1
    assert day_03.part_two(data4) == 6
    assert day_03.part_two(data5) == 6
    assert day_03.part_two(data6) == 5
    assert day_03.part_two(data7) == 196