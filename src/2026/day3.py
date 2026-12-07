from utils import get_input

url = "https://adventofcode.com/2026/day/3/input"


def main(forest):
    count = 0
    n = len(forest)
    for i in range(n - 1):
        for j in range(n - 1):
            for k in range(1, n - max(i, j)):
                if (
                    forest[i][j] == "#"
                    and forest[i + k][j] == "#"
                    and forest[i][j + k] == "#"
                    and forest[i + k][j + k] == "#"
                ):
                    count += 1
    return count


def rotation(forest):
    count = 0
    n = len(forest)
    for i in range(n - 1):
        for j in range(n - 1):
            for k in range(1, n - max(i, j)):
                for r in range(k):
                    if (
                        forest[i][j + r] == "#"
                        and forest[i + k - r][j] == "#"
                        and forest[i + r][j + k] == "#"
                        and forest[i + k][j + k - r] == "#"
                    ):
                        count += 1
    return count


if __name__ == "__main__":
    test_grid = ["#####"] * 5
    print(f"Test: {main(test_grid)}")
    print(f"Solution: {main(get_input(url))}")
    test_grid = ["#######"] * 7
    print(f"Test: {rotation(test_grid)}")
    print(f"Solution: {rotation(get_input(url))}")
