import math
from heapq import heappop, heappush


def dijkstra(
    graph,
    initial,
    final=None,
    distances=None,
    heuristic=lambda node1, node2: 0,
):
    # find shortest path starting from initial node to final node
    # if there is no final node, returns shortest path to every reachable node
    # complexity: O(E.log(N))
    if distances is None:
        distances = {}
    colors = {}
    _distances = {}
    prec = {}
    for n in graph.keys():
        colors[n] = 0
        _distances[n] = float("inf")

    heap = [(0, initial)]
    _distances[initial] = 0
    prec[initial] = None

    while heap:
        _, node = heappop(heap)
        if node == final:
            path = [node]
            while prec[node]:
                node = prec[node]
                path.append(node)
            path.reverse()
            return _distances[final], path
        if colors[node] == 0:
            colors[node] = 1
            for neighbour in graph[node]:
                d = _distances[node] + distances.get((node, neighbour), 1)
                if d < _distances[neighbour]:
                    prec[neighbour] = node
                    heappush(heap, (d + heuristic(neighbour, final), neighbour))
                    _distances[neighbour] = d
    if final == None:
        return _distances, prec
    return float("inf"), []


def _manhattan_heuristic(node1, node2):
    i1, j1 = node1
    i2, j2 = node2
    return abs(i2 - i1) + abs(j2 - j1)


def a_star_manhattan(graph, initial, final, distances):
    return dijkstra(graph, initial, final, distances, _manhattan_heuristic)


def _euclidean_heuristic(node1, node2):
    i1, j1 = node1
    i2, j2 = node2
    return math.sqrt((i2 - i1) ** 2 + (j2 - j1) ** 2)


def a_star_euclidean(graph, initial, final, distances):
    return dijkstra(graph, initial, final, distances, _euclidean_heuristic)


def herman_miller(graph, distances=None):
    _distances = {
        (node1, node2): (1 if node2 in graph[node1] else float("inf"))
        if distances is None
        else distances.get((node1, node2), float("inf"))
        for node1 in graph
        for node2 in graph
    }
    for node in graph:
        _distances[(node, node)] = 0

    for node1 in graph:
        for node2 in graph:
            for node3 in graph:
                _distances[(node1, node2)] = min(
                    _distances[(node1, node2)],
                    _distances[(node1, node3)] + _distances[(node3, node2)],
                )
    return _distances
