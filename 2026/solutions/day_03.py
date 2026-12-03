def part_one(data):
    trees = []
    size = len(data)

    for line in data:
        for tree in line:
            trees.append(tree)

    counter = 0
    for i in range(len(trees)):
        if trees[i] == "#":
            for t in range(len(trees)):
                if trees[t] == "." or i == t:
                    continue

                index = i // size, i % size
                compare_index = t // size, t % size
                row = compare_index[0] - index[0]
                col = compare_index[1] - index[1]

                if row == 0 and col > 0:
                    if index[0] + col < size:
                        check1 = (index[0] + col) * size + index[1]
                        check2 = (compare_index[0] + col) * size + compare_index[1]

                        if trees[check1] == "#" and trees[check2] == "#":
                            counter += 1


    return counter


def part_two(data):
    trees = []
    size = len(data)

    for line in data:
        for tree in line:
            trees.append(tree)

    counter = 0
    for i in range(len(trees)):
        if trees[i] == "#":
            for t in range(len(trees)):
                if trees[t] == "." or i == t:
                    continue

                index = i // size, i % size
                compare_index = t // size, t % size
                row = compare_index[0] - index[0]
                col = compare_index[1] - index[1]

                if index[0] + col < size:
                    if row == 0 and col > 0:
                        check1 = (index[0] + col) * size + index[1]
                        check2 = (compare_index[0] + col) * size + compare_index[1]

                        if trees[check1] == "#" and trees[check2] == "#":
                            counter += 1
                    elif row > 0 and col > 0:
                        if compare_index[0] + col < size and index[1] - row >= 0:
                            check1 = (index[0] + col) * size + index[1] - row
                            check2 = (compare_index[0] + col) * size + compare_index[1] - row

                            if trees[check1] == "#" and trees[check2] == "#":
                                counter += 1


    return counter