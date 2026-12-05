"""Problem: 0/1 Knapsack (Backtracking)

Given equal-length weights and values lists and a nonnegative integer capacity,
return the maximum total value with total weight <= capacity. Each item may
be used at most once. Weights are positive integers; values are nonnegative.
Use include/exclude backtracking, pruning choices that exceed capacity.

Example: weights = [10, 20, 30], values = [60, 100, 120], capacity = 50 -> 220.
Expected complexity: O(2^n) time, O(n) auxiliary space.
"""


def knapsack(weights, values, capacity):
    # TODO: recursively include/exclude each item, keeping the best feasible value.
    pass


if __name__ == "__main__":
    assert knapsack([10, 20, 30], [60, 100, 120], 50) == 220
    assert knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
    assert knapsack([2], [3], 4) == 3
    assert knapsack([5], [10], 4) == 0
    assert knapsack([1, 2], [3, 4], 0) == 0
    assert knapsack([], [], 10) == 0
    print("All tests passed")
