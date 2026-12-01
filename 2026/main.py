from solutions.day_01 import part_one, part_two

def main():
    with open('tests/test_day_01.txt', 'r') as f:
        testdata = [line.strip() for line in f.readlines()]
    with open('inputs/day_01.txt', 'r') as f:
        data = [line.strip() for line in f.readlines()]

    #print(f"Test part 1: ", part_one(testdata))
    #print(f"Test part 2: ", part_two(testdata))
    print(f"Part 1: ", part_one(data))
    print(f"Part 2: ", part_two(data))

if __name__ == "__main__":
    main()