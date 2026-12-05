"""Problem: Longest Common Subsequence

Return the length of the longest common subsequence of strings a and b.
A subsequence preserves order but need not be contiguous.

Example: a = 'AGGTAB', b = 'GXTXAYB' -> 4 ('GTAB').
Expected complexity: O(m*n) time, O(m*n) auxiliary space.
"""


def lcs_length(a, b):
    # TODO: use prefix lengths as states; match characters or skip one.
    pass


if __name__ == "__main__":
    assert lcs_length("AGGTAB", "GXTXAYB") == 4
    assert lcs_length("abcde", "ace") == 3
    assert lcs_length("abc", "abc") == 3
    assert lcs_length("abc", "def") == 0
    assert lcs_length("aaaa", "aa") == 2
    assert lcs_length("", "abc") == 0
    assert lcs_length("", "") == 0
    print("All tests passed")
