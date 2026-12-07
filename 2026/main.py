from solutions.day_07 import part_one#, part_two


def main():
    with open('inputs/day_07.txt', 'r') as f:
        data = [line.strip() for line in f.readlines()]
    # with open('tests/test_day_07/test_01.txt', 'r') as f:
    #     data = [line.strip() for line in f.readlines()]

    print(f"Part 1: ", part_one(data))
    #print(f"Part 2: ", part_two(data))


if __name__ == "__main__":
    main()