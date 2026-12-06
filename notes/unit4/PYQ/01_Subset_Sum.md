# Subset Sum — 2025 Q6(a), 8 marks

Like knapsack backtracking: include or exclude each number. Unlike knapsack, print every selection whose sum equals M. Inputs are positive, so once sum > M no continuation can fix it. Increment i in both branches because each number may be used once.

## Pseudocode

```text
SubsetSum(i, sum, selected):

    // Have I reached the required sum?
    if sum == M:
        print selected
        return

    // Have I exceeded the target or run out of numbers?
    if sum > M OR i > n:
        return

    // Include the current number
    append S[i] to selected

    // Explore combinations containing this number
    SubsetSum(i+1, sum+S[i], selected)

    // Undo the inclusion
    remove last element from selected

    // Explore combinations without this number
    SubsetSum(i+1, sum, selected)
```

## Dry run and complexity

Initial call: SubsetSum(1, 0, []). PYQ: S=[5,7,10,12,15,18,20], M=35. Include-first path reaches sums 5,12,22,34,49; prune 49 and undo 15. Continue until all branches are exhausted.

All solutions:
- 15 + 20 = 35
- 5 + 10 + 20 = 35
- 5 + 12 + 18 = 35
- 7 + 10 + 18 = 35

Time O(2^n) excluding printing; space O(n).
