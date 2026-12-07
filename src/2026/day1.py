from utils import get_input

url = "https://adventofcode.com/2026/day/1/input"


def main():
    occ = {}
    for line in get_input(url):
        occ[line] = occ.get(line, 0) + 1

    sorted_occ = sorted(occ.keys(), key=lambda key: -occ[key])
    return int(sorted_occ[0]) * int(sorted_occ[1]) * int(sorted_occ[2])


if __name__ == "__main__":
    print(f"Solution: {main()}")
