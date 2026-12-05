"""Reference solution: Longest Common Subsequence

Return the length of the longest common subsequence of strings a and b.
A subsequence preserves order but need not be contiguous.
Time: O(m*n). Auxiliary space: O(m*n).
"""


def lcs_length(a, b):
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]


if __name__ == "__main__":
    assert lcs_length("AGGTAB", "GXTXAYB") == 4
    assert lcs_length("abcde", "ace") == 3
    assert lcs_length("abc", "abc") == 3
    assert lcs_length("abc", "def") == 0
    assert lcs_length("aaaa", "aa") == 2
    assert lcs_length("", "abc") == 0
    assert lcs_length("", "") == 0
    print("All tests passed")
