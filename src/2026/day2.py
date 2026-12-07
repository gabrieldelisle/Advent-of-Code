from utils import get_input

url = "https://adventofcode.com/2026/day/2/input"


pattern = "roygbv"
indexes = {}
distances = {}
for i in range(6):
    indexes[pattern[i]] = (i - 1) % 6 + 1
    for j in range(6):
        distances[(pattern[i], pattern[j])] = (j - i - 1) % 6 + 1


def main(line):
    total = 0
    previous = "r"
    for current in line:
        total += distances[(previous, current)]
        previous = current
    return total


if __name__ == "__main__":
    print(f"Test: {main('obbvb')}")
    print(f"Solution: {main(get_input(url)[0][:-1])}")
    print(
        f"Solution: {main(sorted(get_input(url)[0][:-1], key=lambda x: -indexes[x]))}"
    )
