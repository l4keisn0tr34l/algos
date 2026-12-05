"""Reference solution: Rod Cutting (Dynamic Programming)

prices[i - 1] is the price of a piece of length i. Cut a rod of length n
into positive integer lengths to maximize revenue; the entire rod must be sold.
Assume 0 <= n <= len(prices). Return the maximum revenue.
Time: O(n^2). Auxiliary space: O(n).
"""


def rod_cutting(prices, n):
    dp = [0] + [float('-inf')] * n
    for length in range(1, n + 1):
        for cut in range(1, length + 1):
            dp[length] = max(dp[length], prices[cut - 1] + dp[length - cut])
    return dp[n]


if __name__ == "__main__":
    assert rod_cutting([1, 5, 8, 9, 10, 17, 17, 20], 8) == 22
    assert rod_cutting([1, 5, 8, 9], 4) == 10
    assert rod_cutting([3], 1) == 3
    assert rod_cutting([-2, -5], 2) == -4
    assert rod_cutting([], 0) == 0
    print("All tests passed")
