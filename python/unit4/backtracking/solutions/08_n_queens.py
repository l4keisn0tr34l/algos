"""Reference solution: N-Queens (Backtracking)

Return every placement of n queens on an n x n board with no shared row,
column, or diagonal. Each solution is a list where solution[row] is the
0-based column of its queen. Return solutions in lexicographic order.
Assume n >= 0; n=0 has one empty placement, [[]]. Use n=8 for 8-queens.
Time: O(n*n!) as an upper bound, plus O(n*S) for copying S solutions.
Auxiliary space: O(n), excluding the O(n*S) output.
"""


def n_queens(n):
    solutions = []
    placement = []
    columns, diagonals_down, diagonals_up = set(), set(), set()

    def place(row):
        if row == n:
            solutions.append(placement[:])
            return
        for col in range(n):
            if col in columns or row - col in diagonals_down or row + col in diagonals_up:
                continue
            placement.append(col)
            columns.add(col)
            diagonals_down.add(row - col)
            diagonals_up.add(row + col)
            place(row + 1)
            placement.pop()
            columns.remove(col)
            diagonals_down.remove(row - col)
            diagonals_up.remove(row + col)

    place(0)
    return solutions


if __name__ == "__main__":
    assert n_queens(4) == [[1, 3, 0, 2], [2, 0, 3, 1]]
    assert n_queens(1) == [[0]]
    assert n_queens(2) == []
    assert n_queens(3) == []
    assert n_queens(0) == [[]]
    solutions = n_queens(8)
    assert len(solutions) == 92
    assert len({tuple(s) for s in solutions}) == 92
    for s in solutions:
        assert len(s) == 8 and all(0 <= c < 8 for c in s)
        assert len(set(s)) == 8
        assert len({r - c for r, c in enumerate(s)}) == 8
        assert len({r + c for r, c in enumerate(s)}) == 8
    print("All tests passed")
