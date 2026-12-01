from collections import Counter


def part_one(data):
    counter = Counter(data)

    result = 1
    for value, count in counter.most_common(3):
        result *= int(value)

    return result


def part_two(data):
    counter = Counter(data)
    least_common = sorted(counter.items(), key=lambda x: int(x[1]), reverse=False)

    result = 1
    for value, count in least_common[:3]:
        result *= int(value)

    return result