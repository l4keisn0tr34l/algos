# Coin Change — 2023 Q6(a), 8 marks

Find all unique combinations using distinct positive denominations unlimited times. Include at the same index, exclude by moving to the next index. This prevents permutations of the same combination.

## Pseudocode

```text
CoinChange(i, sum, selected):

    // Have I reached the required amount?
    if sum == target:
        print selected
        return

    // Have I exceeded the target or run out of coins?
    if sum > target OR i > n:
        return

    // Include the current denomination
    append coin[i] to selected

    // Stay at i: this coin can be used again
    CoinChange(i, sum+coin[i], selected)

    // Undo the inclusion
    remove last element from selected

    // Skip this denomination and try the next
    CoinChange(i+1, sum, selected)
```

## Dry run and complexity

Call CoinChange(1, 0, []). PYQ coins [2,3,5], target 8. Include 2 four times: sums 2,4,6,8; print [2,2,2,2]. Backtrack and try other denominations. All answers: [2,2,2,2], [2,3,3], [3,5]. Since indices never decrease, [5,3] cannot be generated separately. Let d=floor(target/minimum coin); time O(2^(n+d)) loose bound excluding printing; space O(n+d).
