"""Reference solution: 0/1 Knapsack (Dynamic Programming)

Given equal-length weights and values lists and a nonnegative integer capacity,
return the maximum total value with total weight <= capacity. Each item may
be used at most once. Weights are positive integers; values are nonnegative.
Time: O(n*capacity). Auxiliary space: O(n*capacity).
"""


def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for cap in range(capacity + 1):
            dp[i][cap] = dp[i - 1][cap]
            if weights[i - 1] <= cap:
                dp[i][cap] = max(dp[i][cap],
                                 values[i - 1] + dp[i - 1][cap - weights[i - 1]])
    return dp[n][capacity]


if __name__ == "__main__":
    assert knapsack([10, 20, 30], [60, 100, 120], 50) == 220
    assert knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
    assert knapsack([2], [3], 4) == 3  # Cannot reuse the same item.
    assert knapsack([5], [10], 4) == 0
    assert knapsack([1, 2], [3, 4], 0) == 0
    assert knapsack([], [], 10) == 0
    print("All tests passed")
