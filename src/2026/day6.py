from math import sqrt

from graphs import dijkstra
from maths import round


def parse(input):
    graph = {}
    for line in input:
        node, neighbours_string = line.split("-")
        neighbours = neighbours_string.split(",")
        graph[node] = graph.get(node, set()) | set(neighbours)
        for neighbour in neighbours:
            graph[neighbour] = graph.get(neighbour, set()) | {node}

    return graph


def part1(input):
    graph = parse(input)

    while len(graph) > 1:
        graph = {
            node: neighbours
            for node, neighbours in graph.items()
            if len(neighbours) == 4
        }

        for node, neighbours in graph.items():
            graph[node] = {neighbour for neighbour in neighbours if neighbour in graph}

    return next(iter(graph.keys()))


def coordinates(m, o, a, b, l, graph):
    return (
        (dijkstra(graph, o, m)[0] + dijkstra(graph, b, m)[0] - l) / 2,
        (dijkstra(graph, o, m)[0] + dijkstra(graph, a, m)[0] - l) / 2,
    )


def part2(input, initial_coordinates, mystery_node):
    graph = parse(input)
    corners = [node for node in graph if len(graph[node]) == 2]

    o = corners[0]
    l = sqrt(len(graph)) - 1
    a, b = [c for c in corners if dijkstra(graph, o, c)[0] == l]

    nodes123 = initial_coordinates.keys()
    (xp1, yp1), (xp2, yp2), (xp3, yp3) = (
        coordinates(node, o, a, b, l, graph) for node in nodes123
    )
    (x1, y1), (x2, y2), (x3, y3) = (initial_coordinates[node] for node in nodes123)
    (xp_mystery, yp_mystery) = coordinates(mystery_node, o, a, b, l, graph)

    if abs(xp1 - xp2) == abs(x1 - x2) and abs(xp1 - xp3) == abs(x1 - x3):
        if xp1 - xp2 == x1 - x2 and xp1 - xp3 == x1 - x3:
            x_mystery = xp_mystery + x1 - xp1
        else:
            x_mystery = xp1 - xp_mystery + x1
        if yp1 - yp2 == y1 - y2 and yp1 - yp3 == y1 - y3:
            y_mystery = yp_mystery + y1 - yp1
        else:
            y_mystery = yp1 - yp_mystery + y1

    elif abs(xp1 - xp2) == abs(y1 - y2) and abs(xp1 - xp3) == abs(y1 - y3):
        if xp1 - xp2 == y1 - y2:
            y_mystery = y1 + xp_mystery - xp1
        else:
            y_mystery = y1 + xp1 - xp_mystery
        if yp1 - yp2 == x1 - x2:
            x_mystery = x1 + yp_mystery - yp1
        else:
            x_mystery = x1 + yp1 - yp_mystery
    else:
        raise Exception("cant find x")

    return round(x_mystery), round(y_mystery)


if __name__ == "__main__":
    from utils import get_input

    test_input = [
        "7-8",
        "6-9,8",
        "1-4,6",
        "5-7,6,2",
        "9-2,4",
        "3-1",
        "8-3",
    ]
    tests_coordinates = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
    real_input = get_input("https://adventofcode.com/2026/day/6/input")
    real_coordinates = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

    print("=== Part 1 ===")
    print(f"Test: {part1(test_input)}")
    print(f"Solution: {part1(real_input)}")
    print("=== Part 2 ===")
    print(f"Test: {part2(test_input, tests_coordinates, '7')}")
    print(f"Solution: {part2(real_input, real_coordinates, '2026')}")
