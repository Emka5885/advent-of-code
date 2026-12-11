import pytest

from pathlib import Path

from solutions import (day_01, day_02, day_03, day_04, day_05, day_06,
                       day_07, day_10, day_11)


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
@pytest.mark.parametrize("filename, expected", [
    ("test_01.txt", 16),
    ("test_02.txt", 11),
    ("test_03.txt", 30),
    ("test_04.txt", 35),
])
def test_day_02_part_one(filename, expected):
    data = read_test_data(f"test_day_02/{filename}")
    assert day_02.part_one(data) == expected


@pytest.mark.parametrize("filename, expected", [
    ("test_05.txt", 32),
    ("test_06.txt", 33),
    ("test_07.txt", 55),
    ("test_08.txt", 103),
])
def test_day_02_part_two(filename, expected):
    data = read_test_data(f"test_day_02/{filename}")
    assert day_02.part_two(data) == expected


# Day 03
@pytest.mark.parametrize("filename, expected", [
    ("test_01.txt", 1),
    ("test_02.txt", 1),
    ("test_03.txt", 1),
    ("test_04.txt", 1),
    ("test_05.txt", 2),
    ("test_06.txt", 2),
    ("test_07.txt", 2),
    ("test_08.txt", 2),
    ("test_09.txt", 5),
    ("test_10.txt", 30),
])
def test_day_03_part_one(filename, expected):
    data = read_test_data(f"test_day_03/{filename}")
    assert day_03.part_one(data) == expected


@pytest.mark.parametrize("filename, expected", [
    ("test_01.txt", 1),
    ("test_11.txt", 1),
    ("test_12.txt", 1),
    ("test_13.txt", 1),
    ("test_14.txt", 6),
    ("test_15.txt", 6),
    ("test_16.txt", 5),
    ("test_17.txt", 196),
])
def test_day_03_part_two(filename, expected):
    data = read_test_data(f"test_day_03/{filename}")
    assert day_03.part_two(data) == expected


# Day 04
def test_day_04_part_one():
    data = read_test_data("test_day_04/test_01.txt")
    assert day_04.part_one(data) == 16


def test_day_04_part_two():
    data = read_test_data("test_day_04/test_02.txt")
    assert day_04.part_two(data) == 16


# Day 05
def test_day_05_part_one():
    data = read_test_data("test_day_05/test_01.txt")
    assert day_05.part_one(data) == 4268


def test_day_05_part_two():
    data = read_test_data("test_day_05/test_01.txt")
    assert day_05.part_two(data) == 35332647


# Day 06
def test_day_06_part_one():
    data = read_test_data("test_day_06/test_01.txt")
    assert day_06.part_one(data) == 6


def test_day_06_part_two():
    data = read_test_data("test_day_06/test_01.txt")
    assert day_06.part_two_test(data) == (12, 22)


# Day 07
def test_day_07_part_one():
    data = read_test_data("test_day_07/test_01.txt")
    assert day_07.part_one(data) == (10185, 13797)


# Day 10
def test_day_10_part_one():
    data = read_test_data("test_day_10/test_01.txt")
    assert day_10.part_one(data) == 48384


def test_day_10_part_two():
    data = read_test_data("test_day_10/test_01.txt")
    assert day_10.part_two(data) == (21 * 16 * 34)


# Day 11
def test_day_11_part_one():
    data = read_test_data("test_day_11/test_01.txt")
    assert day_11.part_one(data) == 3545