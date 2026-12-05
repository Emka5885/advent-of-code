def part_one(data):
    buttons = [button[1:-1] for button in data[0].split()]

    # Assign a function to each button
    operations = {}
    for button in buttons:
        if button.isdigit():
            operations[button] = lambda x, b=button: int(str(x) + b)
        elif button.startswith("*"):
            operations[button] = lambda x, b=button: x * int(b[1:])
        elif button.startswith("/"):
            operations[button] = lambda x, b=button: x // int(b[1:])
        elif button == "bksp":
            operations[button] = lambda x: x // 10
        elif button == "oct":
            operations[button] = lambda x: int(oct(x)[2:])
        else:
            operations[button] = lambda x, b=button: int(str(x).replace(b[0], b[3]))

    possibilities = {0}
    current = {0}

    # Explore all possible results within three button presses
    for _ in range(3):
        next_values = set()

        # Apply every operation to each current value
        for value in current:
            for operation in operations.values():
                next_values.add(operation(value))

        # Save all results and prepare for the next button press
        possibilities.update(next_values)
        current = next_values

    result = sum(possibilities)

    return result


def part_two(data):
    buttons = [button[1:-1] for button in data[0].split()]

    # Assign a function to each button
    operations = {}
    for button in buttons:
        if button.isdigit():
            operations[button] = lambda x, b=button: int(str(x) + b)
        elif button.startswith("*"):
            operations[button] = lambda x, b=button: x * int(b[1:])
        elif button.startswith("/"):
            operations[button] = lambda x, b=button: x // int(b[1:])
        elif button == "bksp":
            operations[button] = lambda x: x // 10
        elif button == "oct":
            operations[button] = lambda x: int(oct(x)[2:])
        else:
            operations[button] = lambda x, b=button: int(str(x).replace(b[0], b[3]))

    possibilities = {0}
    current = {0}

    # Explore all possible results within three button presses
    while True:
        next_values = set()

        # Apply every operation to each current value
        for value in current:
            for operation in operations.values():
                new_number = operation(value)

                if len(str(new_number)) <= 4:
                    next_values.add(new_number)

        next_values -= possibilities

        if not next_values:
            break

        # Save all results and prepare for the next button press
        possibilities.update(next_values)
        current = next_values

    result = sum(possibilities)

    return result