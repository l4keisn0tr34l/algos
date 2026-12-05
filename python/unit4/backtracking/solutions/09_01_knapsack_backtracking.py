"""Reference solution: 0/1 Knapsack (Backtracking)

Given equal-length weights and values lists and a nonnegative integer capacity,
return the maximum total value with total weight <= capacity. Each item may
be used at most once. Weights are positive integers; values are nonnegative.
Use include/exclude backtracking, pruning choices that exceed capacity.
Time: O(2^n). Auxiliary space: O(n).
"""


def knapsack(weights, values, capacity):
    best = 0

    def search(index, weight, value):
        nonlocal best
        if index == len(weights):
            best = max(best, value)
            return
        if weight + weights[index] <= capacity:
            search(index + 1, weight + weights[index], value + values[index])
        search(index + 1, weight, value)

    search(0, 0, 0)
    return best


if __name__ == "__main__":
    assert knapsack([10, 20, 30], [60, 100, 120], 50) == 220
    assert knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
    assert knapsack([2], [3], 4) == 3
    assert knapsack([5], [10], 4) == 0
    assert knapsack([1, 2], [3, 4], 0) == 0
    assert knapsack([], [], 10) == 0
    print("All tests passed")
