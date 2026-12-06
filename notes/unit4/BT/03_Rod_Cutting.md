# Rod Cutting using recursive backtracking

Choose a first piece j, earn p[j], and recursively solve the remaining length n-j. Try all j and retain the maximum. No memoization or explicit pruning; this is exhaustive recursive search.

## Pseudocode

```text
RodCutting(n):

    // Is there nothing left to sell?
    if n == 0:
        return 0

    // Initialize the maximum revenue
    best = -INFINITY

    // Try every possible first-piece length
    for j = 1 to n:

        // Sell this piece and explore the remainder
        revenue = p[j] + RodCutting(n-j)

        // Keep the most profitable choice
        best = max(best, revenue)

    return best
```

## Dry run and complexity

Call RodCutting(4) with prices [1,5,8,9] indexed from 1. RC(0)=0, RC(1)=1, RC(2)=5, RC(3)=8. RC(4)=max(1+8,5+5,8+1,9+0)=10. RC(2) is recalculated in several branches. Time O(2^n), space O(n).
