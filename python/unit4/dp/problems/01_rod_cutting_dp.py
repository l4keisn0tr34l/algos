"""Problem: Rod Cutting (Dynamic Programming)

prices[i - 1] is the price of a piece of length i. Cut a rod of length n
into positive integer lengths to maximize revenue; the entire rod must be sold.
Assume 0 <= n <= len(prices). Return the maximum revenue.

Example: prices = [1, 5, 8, 9], n = 4 -> 10 (two pieces of length 2).
Expected complexity: O(n^2) time, O(n) auxiliary space.
"""


def rod_cutting(prices, n):
    # TODO: let dp[length] be the best revenue; try every possible first cut.
    pass


if __name__ == "__main__":
    assert rod_cutting([1, 5, 8, 9, 10, 17, 17, 20], 8) == 22
    assert rod_cutting([1, 5, 8, 9], 4) == 10
    assert rod_cutting([3], 1) == 3
    assert rod_cutting([-2, -5], 2) == -4
    assert rod_cutting([], 0) == 0
    print("All tests passed")
