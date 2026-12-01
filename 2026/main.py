from solutions.day_01 import part_one

def main():
    with open('tests/test_day_01.txt', 'r') as f:
        testdata = [line.strip() for line in f.readlines()]
    with open('inputs/day_01.txt', 'r') as f:
        data = [line.strip() for line in f.readlines()]

    #print(f"Test part 1: ", part_one(testdata))
    print(f"Part 1: ", part_one(data))

if __name__ == "__main__":
    main()