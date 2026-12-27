eps = 1e-12


class NoSolution(Exception):
    pass


def solve_system(A: list[list[float]], y: list[float]) -> list[float]:
    """
    Solves Ax = y and returns (one of) the solution for x
    complexity O(n^3)
    """
    assert len(A) == len(y)
    n = len(A)
    if n == 1:
        if abs(A[0][0]) < eps:
            return [0]
        return [y[0] / A[0][0]]

    # Gaussian Pivot
    i = 0
    rank = n
    columns = list(range(n))
    while i < rank:
        pivot = i
        for j in range(i, n):
            if abs(A[j][i]) > abs(A[pivot][i]):
                pivot = j

        if abs(A[pivot][i]) < eps:
            rank -= 1
            for k in range(n):
                A[k][i], A[k][rank] = A[k][rank], A[k][i]
            columns[i], columns[rank] = columns[rank], columns[i]
            continue

        if pivot != i:
            A[i], A[pivot] = A[pivot], A[i]
            y[i], y[pivot] = y[pivot], y[i]

        y[i] /= A[i][i]
        for j in range(n - 1, i - 1, -1):
            A[i][j] /= A[i][i]

        for j in range(i + 1, n):
            y[j] -= A[j][i] * y[i]
            for k in range(n - 1, i - 1, -1):
                A[j][k] -= A[j][i] * A[i][k]

        i += 1

    # Consistency
    for i in range(rank, n):
        if abs(y[i]) > eps:
            raise NoSolution()
        y[i] = 0

    # Solving up
    for i in range(rank - 1, 0, -1):
        for j in range(i - 1, -1, -1):
            y[j] -= y[i] * A[j][i]

    return [y[columns[i]] for i in range(n)]


if __name__ == "__main__":
    x = solve_system([[1, 0, 0], [0, 0, 0], [0, 0, 1]], [1, 2, 3])
    print(x)
