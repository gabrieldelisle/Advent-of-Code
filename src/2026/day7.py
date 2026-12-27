import re

from linalg import solve_system
from maths import round


def find(input, symbol):
    instructions = {}
    for l in input:
        match = re.match(r"(\w+) is (.*)", l)
        assert match is not None
        instructions[match.group(1)] = match.group(2)

    memo = {}
    pile = [symbol]
    while pile:
        node = pile.pop()
        if match := re.match(r"at ([-\d]+),([-\d]+)", instructions[node]):
            memo[node] = (int(match.group(1)), int(match.group(2)))
        if match := re.match(
            r"([-\+]?)(\d+),([-\+]?)(\d+) from (\w+)", instructions[node]
        ):
            dependence_node = match.group(5)
            if dependence_node in memo:
                x, y = memo[dependence_node]
                x1, y1 = int(match.group(2)), int(match.group(4))
                x_sign, y_sign = (match.group(1) == "+"), (match.group(3) == "+")
                memo[node] = (
                    x + x1 if x_sign else x - x1,
                    y + y1 if y_sign else y - y1,
                )
                continue
            pile.append(node)
            pile.append(dependence_node)

        if match := re.match(r"between (\w+) and (\w+)", instructions[node]):
            dependence_node_1 = match.group(1)
            dependence_node_2 = match.group(2)
            if (dependence_node_1 in memo) and (dependence_node_1 in memo):
                x1, y1 = memo[dependence_node_1]
                x2, y2 = memo[dependence_node_2]
                memo[node] = ((x1 + x2) / 2, (y1 + y2) / 2)
                continue
            pile.append(node)
            if dependence_node_1 not in memo:
                pile.append(dependence_node_1)
            if dependence_node_2 not in memo:
                pile.append(dependence_node_2)
    return memo[symbol]


def dependencies(node, instruction):
    if match := re.match(r"([-\+]?)(\d+),([-\+]?)(\d+) from (\w+)", instruction):
        return [node, match.group(5)]
    if match := re.match(r"between (\w+) and (\w+)", instruction):
        return [node, match.group(1), match.group(2)]
    return [node]


def translate(line, columns):
    match = re.match(r"(\w+) is (.*)", line)
    assert match is not None
    node = match.group(1)
    instruction = match.group(2)

    A = [0] * len(columns)

    if match := re.match(r"at ([-\d]+),([-\d]+)", instruction):
        A[columns[node]] = 1
        return A, float(match.group(1)), float(match.group(2))

    if match := re.match(r"([-\+]?)(\d+),([-\+]?)(\d+) from (\w+)", instruction):
        node_1 = match.group(5)
        x1, y1 = float(match.group(2)), float(match.group(4))
        x_sign, y_sign = (match.group(1) == "+"), (match.group(3) == "+")
        A[columns[node]] = 1
        A[columns[node_1]] = -1
        return A, x1 if x_sign else -x1, y1 if y_sign else -y1

    if match := re.match(r"between (\w+) and (\w+)", instruction):
        node_1 = match.group(1)
        node_2 = match.group(2)
        A[columns[node]] = 1
        A[columns[node_1]] = -1 / 2
        A[columns[node_2]] = -1 / 2
        return A, 0, 0

    raise ValueError("Unknown instruction")


def simplify(A, x, y, columns, symbol):
    columns_index = {c: i for i, c in enumerate(columns)}
    pile = [symbol]
    nodes = set()

    while pile:
        node = pile.pop()
        nodes.add(node)
        for i in range(len(A)):
            if A[i][columns_index[node]] != 0:
                for j in range(len(A[i])):
                    if (A[i][j] != 0) and (columns[j] not in nodes):
                        pile.append(columns[j])

    A = [
        [A[i][j] for j in range(len(A[i])) if columns[j] in nodes]
        for i in range(len(A))
    ]
    lines_with_nodes = [
        i for i in range(len(A)) if any(A[i][j] != 0 for j in range(len(A[i])))
    ]

    return (
        [A[i] for i in lines_with_nodes],
        [x[i] for i in lines_with_nodes],
        [y[i] for i in lines_with_nodes],
        [c for c in columns if c in nodes],
    )


def find3(input, symbol):
    columns = set()
    for line in input:
        match = re.match(r"(\w+) is (.*)", line)
        assert match is not None
        node = match.group(1)
        columns.add(node)
        for dep in dependencies(node, match.group(2)):
            columns.add(dep)
    columns = list(columns)
    columns_index = {c: i for i, c in enumerate(columns)}

    A, x, y = [], [], []

    for line in input:
        A_i, x_i, y_i = translate(line, columns_index)
        A.append(A_i)
        x.append(x_i)
        y.append(y_i)

    A, x, y, columns = simplify(A, x, y, columns, symbol)
    columns_index = {c: i for i, c in enumerate(columns)}

    while len(A) < len(columns):
        A.append([0] * len(columns))
        x.append(0)
        y.append(0)

    A_copy = [[A[i][j] for j in range(len(A[0]))] for i in range(len(A))]
    xs = solve_system(A_copy, x)
    ys = solve_system(A, y)

    return (
        round(xs[columns_index[symbol]]),
        round(ys[columns_index[symbol]]),
    )


def part1(input):
    return find(input, "SHOVEL")


def part2(input):
    return find3(input, "X")


if __name__ == "__main__":
    from utils import get_input

    test_input = [
        "A is at 10606,13707",
        "B is +17,-161 from A",
        "C is -91,+60 from D",
        "E is at 10379,13888",
        "G is +0,-0 from H",
        "SHOVEL is between F and C",
        "F is at 9960,13817",
        "D is between E and B",
    ]
    real_input = get_input("https://adventofcode.com/2026/day/7/input")

    print("=== Part 1 ===")
    print(f"Test: {part1(test_input)}")
    print(f"Solution: {part1(real_input)}")
    print("=== Part 2 ===")
    # print(f"Test: {part2(test_input)}")
    print(f"Solution: {part2(real_input)}")
