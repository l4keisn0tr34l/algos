"""Reference solution: Rod Cutting (Backtracking)

prices[i - 1] is the price of a piece of length i. Cut a rod of length n
into positive integer lengths to maximize revenue; the entire rod must be sold.
Assume 0 <= n <= len(prices). Return the maximum revenue.
Try every possible next cut without memoization, then compare with the DP version.
Time: O(2^n). Auxiliary space: O(n).
"""


def rod_cutting(prices, n):
    best = float('-inf')

    def search(remaining, revenue):
        nonlocal best
        if remaining == 0:
            best = max(best, revenue)
            return
        for cut in range(1, remaining + 1):
            search(remaining - cut, revenue + prices[cut - 1])

    search(n, 0)
    return best


if __name__ == "__main__":
    assert rod_cutting([1, 5, 8, 9, 10, 17, 17, 20], 8) == 22
    assert rod_cutting([1, 5, 8, 9], 4) == 10
    assert rod_cutting([3], 1) == 3
    assert rod_cutting([-2, -5], 2) == -4
    assert rod_cutting([], 0) == 0
    print("All tests passed")
