"""Problem: Matrix Chain Multiplication

Matrix i has dimensions dims[i - 1] x dims[i] (1-based indexing).
Return the minimum scalar multiplications needed to multiply the chain.
Dimensions are positive integers. Fewer than two matrices cost 0.

Example: dims = [40, 20, 30, 10, 30] -> 26000.
Expected complexity: O(n^3) time, O(n^2) auxiliary space, for n matrices.
"""


def matrix_chain_order(dims):
    # TODO: build dp[i][j] by increasing chain length; try every split k.
    pass


if __name__ == "__main__":
    assert matrix_chain_order([40, 20, 30, 10, 30]) == 26000
    assert matrix_chain_order([30, 35, 15, 5, 10, 20, 25]) == 15125
    assert matrix_chain_order([10, 20, 30]) == 6000
    assert matrix_chain_order([10, 20]) == 0
    assert matrix_chain_order([10]) == 0
    assert matrix_chain_order([]) == 0
    print("All tests passed")
