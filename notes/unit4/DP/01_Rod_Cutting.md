# Rod cutting
Given a rod of length n and selling price p[j] for each piece length j, maximize revenue while selling the entire rod. Repeated lengths are allowed.

## Derive the formula
Define dp[i] as the maximum revenue from length i. Choose a first piece j. Selling it earns p[j], leaving i-j units. The remainder can be cut further, so its revenue is dp[i-j], not p[i-j]. Add the two revenues. Try all j from 1 to i, including j=i (no cut).

`dp[i] = max over 1 <= j <= i of (p[j] + dp[i-j])`.

`dp[0]=0`: nothing to sell. Smaller lengths must be calculated first since i-j<i. Keeping only the maximum for each length is safe: adding the same first-piece price to a smaller revenue can never beat adding it to a larger one.

```text
RodCutting(p, n):

    // An empty rod earns nothing
    dp[0] = 0

    // Solve smaller rod lengths first
    for i = 1 to n:

        // Initialize the maximum revenue
        dp[i] = -INFINITY

        // Try every possible first-piece length
        for j = 1 to i:

            // Sell this piece and optimize the rest
            dp[i] = max(dp[i], p[j] + dp[i-j])

    // Return the best revenue for the entire rod
    return dp[n]
```
Negative infinity ensures the first candidate wins even for negative prices; zero also works for nonnegative prices.

## Dry run
Prices for lengths 1,2,3,4 are 1,5,8,9.

| i | j=1 | j=2 | j=3 | j=4 | dp[i] |
|---|---|---|---|---|---|
|0|—|—|—|—|0|
|1|1+0|—|—|—|1|
|2|1+1|5+0|—|—|5|
|3|1+5|5+1|8+0|—|8|
|4|1+8|5+5|8+1|9+0|10|

For i=4, running maximum changes -infinity -> 9 -> 10 -> 10 -> 10. Optimal cuts: 2+2. The table shows working; only the last column is stored by the algorithm.
Time: 1+2+...+n=n(n+1)/2 = Theta(n²). Space: Theta(n).
