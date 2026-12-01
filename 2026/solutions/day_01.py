from collections import Counter

def part_one(data):
    counter = Counter(data)

    result = 1
    for value, count in counter.most_common(3):
        result *= int(value)

    return result