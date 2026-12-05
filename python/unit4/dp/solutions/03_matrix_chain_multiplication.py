"""Reference solution: Matrix Chain Multiplication

Matrix i has dimensions dims[i - 1] x dims[i] (1-based indexing).
Return the minimum scalar multiplications needed to multiply the chain.
Dimensions are positive integers. Fewer than two matrices cost 0.
Time: O(n^3). Auxiliary space: O(n^2), for n matrices.
"""


def matrix_chain_order(dims):
    n = len(dims) - 1
    if n <= 1:
        return 0
    dp = [[0] * n for _ in range(n)]
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            dp[i][j] = min(
                dp[i][k] + dp[k + 1][j] + dims[i] * dims[k + 1] * dims[j + 1]
                for k in range(i, j)
            )
    return dp[0][n - 1]


if __name__ == "__main__":
    assert matrix_chain_order([40, 20, 30, 10, 30]) == 26000
    assert matrix_chain_order([30, 35, 15, 5, 10, 20, 25]) == 15125
    assert matrix_chain_order([10, 20, 30]) == 6000
    assert matrix_chain_order([10, 20]) == 0
    assert matrix_chain_order([10]) == 0
    assert matrix_chain_order([]) == 0
    print("All tests passed")
