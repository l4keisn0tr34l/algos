# 0/1 knapsack (DP)
Choose a subset of items with total weight at most W and maximum profit. Each item can be used once. Assume positive integer weights.

## Derive the formula
dp[i][w] = best profit using the first i items with capacity w. These are hypothetical smaller bags, not different physical bags. Item i has weight weight[i] and profit profit[i].
- Exclude: dp[i-1][w]. No capacity used, current item no longer available.
- Include: profit[i]+dp[i-1][w-weight[i]]. Gain its profit and solve the remaining capacity with previous items only.
Take max of these if weight[i]<=w. Otherwise only exclusion is legal. Using i rather than i-1 in the inclusion term would allow repeated use (unbounded knapsack).
Base: dp[0][w]=0 and dp[i][0]=0. Fill rows in increasing item count.
```text
Knapsack(weight, profit, n, W):

    // Empty bag or no items means zero profit
    initialize dp[0..n][0..W] to 0

    // Consider each item
    for i = 1 to n:

        // Try every possible bag capacity
        for w = 0 to W:

            // Can the current item fit?
            if weight[i] <= w:

                // Choose between excluding
                // and including the current item
                dp[i][w] = max(
                    dp[i-1][w],
                    profit[i] + dp[i-1][w-weight[i]]
                )

            else:

                // Item cannot fit, so exclude it
                dp[i][w] = dp[i-1][w]

    // Return maximum achievable profit
    return dp[n][W]
```
## Dry run
W=5; items (weight,profit)=(2,12),(3,20),(2,15).
| Items / capacity |0|1|2|3|4|5|
|---|---|---|---|---|---|---|
|0|0|0|0|0|0|0|
|1|0|0|12|12|12|12|
|2|0|0|12|20|20|32|
|3|0|0|15|20|27|35|
dp[3][5]=max(dp[2][5],15+dp[2][3])=max(32,35)=35. Items 2 and 3.
To reconstruct, start at (n,W). If dp[i][w] differs from dp[i-1][w], take i and subtract its weight from w; decrement i either way. Equality allows exclusion.
Time Theta(nW), space Theta(nW). This is pseudo-polynomial because W is a number whose encoding takes only O(log W) bits. One-row optimization iterates capacities downward to prevent item reuse.
