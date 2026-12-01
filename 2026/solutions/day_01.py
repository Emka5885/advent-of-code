def part_one(data):
    data.sort()
    counter = {}
    count = 1
    previous = None
    for i in data:
        if i == previous:
            count += 1
        else:
            if previous is not None:
                counter[previous] = count
                count = 1
        previous = i
    counter[previous] = count

    sorted_counter = sorted(counter.items(), key=lambda x: x[1], reverse=True)

    result = 1
    for i in range(3):
        result *= int(sorted_counter[i][0])

    return result