# 11 — Longest Common Subsequence using DP

## Problem

Given two strings `X` and `Y`, find the longest subsequence common to both.

Subsequence does not need to be contiguous.

## DP State

```text
L[i][j] = length of LCS of X[0...i-1] and Y[0...j-1]
```

Here `m = len(X)` and `n = len(Y)`. The indices `i` and `j` count prefix lengths, and the entry stores a subsequence length. The final characters of nonempty prefixes are at positions `i-1` and `j-1` because positions start at 0. Initialize the empty-prefix row and column to 0. Fill the other entries from upper left to lower right so the up, left, and diagonal neighbors have already been computed.

If both final characters match, append that character to the best answer for the two shorter prefixes. This increases its length by 1. Any common subsequence using either final position loses one character when you remove its last match. What remains fits both shorter prefixes. A subsequence using neither last position already fits both shorter prefixes. This shows the diagonal plus 1 is achievable and cannot be exceeded. If the final characters differ, a common subsequence cannot use both final positions, so skip at least one and use the better of the two resulting subproblems.

## Recurrence

If characters match:

```text
X[i-1] == Y[j-1]
L[i][j] = 1 + L[i-1][j-1]
```

Otherwise:

```text
L[i][j] = max(L[i-1][j], L[i][j-1])
```

## Direction Table

Use a direction table to reconstruct LCS:

```text
D = diagonal match
U = came from up
L = came from left
```

At a matching cell record `D`; move diagonally and save the character. At a mismatch record `U` if the upper cell has the better length, or `L` if the left cell does. Either choice works on a tie. Start at `L[m][n]` to recover the answer for both full strings. For `X = AB` and `Y = AC`, the final characters differ and both predecessors have length 1. Following the upper cell and then left gets to the A/A match. Collect that A and move diagonally to the empty prefixes. Reverse the saved characters after tracing, since the traversal finds the last character first.

## Complexity

```text
Time: O(mn)
Space: O(mn)
```

Each of the two tables allocates `(m+1)(n+1)` cells. Every cell needs a constant number of lookups and comparisons, giving the stated `O(mn)` bounds for nonempty strings. Each traceback step decreases at least one index, so tracing and reversing the output take at most `O(m+n)` time. See the [full recurrence and dry run](../../notes/unit4/dp/03_longest_common_subsequence.md).
