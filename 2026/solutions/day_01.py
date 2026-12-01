from collections import Counter

def part_one(data):
    counter = Counter(data)

    result = 1
    for value, count in counter.most_common(3):
        result *= int(value)

    return result

def part_two(data):
    counter = Counter(data)
    most_common = counter.most_common()
    sorted_common = sorted(most_common, key=lambda x: int(x[1]), reverse=False)

    counter = 0
    result = 1
    while counter < 3 and sorted_common:
        value, count = sorted_common.pop(0)
        counter += 1
        result *= int(value)

    return result