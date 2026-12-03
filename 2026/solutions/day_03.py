def init_data(data):
    trees = [tree for line in data for tree in line]
    size = len(data)

    # Store tree indices and their grid coordinates.
    tree_positions = {
        i: divmod(i, size)
        for i, tree in enumerate(trees)
        if tree == "#"
    }

    return tree_positions, size, 0


def part_one(data):
    tree_positions, size, counter = init_data(data)

    for i, (row1, col1) in tree_positions.items():
        for t, (row2, col2) in tree_positions.items():
            vertically = row2 - row1
            horizontally = col2 - col1

            # Only consider horizontal sides going to the right
            if vertically != 0 or horizontally <= 0:
                continue

            # Check if the square fits within the grid
            if row1 + horizontally >= size:
                continue

            # Find the two bottom corners
            offset = horizontally * size
            check1 = i + offset
            check2 = t + offset

            if check1 in tree_positions and check2 in tree_positions:
                counter += 1

    return counter


def part_two(data):
    tree_positions, size, counter = init_data(data)

    for i, (row1, col1) in tree_positions.items():
        for t, (row2, col2) in tree_positions.items():
            vertically = row2 - row1
            horizontally = col2 - col1

            # Only consider sides going right or down-right
            if horizontally <= 0 or vertically < 0:
                continue

            # Check if the square fits within the grid
            if row2 + horizontally >= size or col1 - vertically < 0:
                continue

            # Find the other two corners by rotating the side by 90 degrees
            offset = horizontally * size - vertically
            check1 = i + offset
            check2 = t + offset

            if check1 in tree_positions and check2 in tree_positions:
                counter += 1

    return counter