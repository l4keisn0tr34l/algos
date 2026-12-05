"""Problem: N-Queens (Backtracking)

Return every placement of n queens on an n x n board with no shared row,
column, or diagonal. Each solution is a list where solution[row] is the
0-based column of its queen. Return solutions in lexicographic order.
Assume n >= 0; n=0 has one empty placement, [[]]. Use n=8 for 8-queens.

Example: n = 4 -> [[1, 3, 0, 2], [2, 0, 3, 1]].
Expected time: O(n*n!) upper bound, plus O(n*S) for copying S solutions.
Auxiliary space: O(n), excluding the O(n*S) output.
"""


def n_queens(n):
    # TODO: place one queen per row; track columns and row-col / row+col diagonals.
    # Try columns in ascending order and undo each placement after recursion.
    pass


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
