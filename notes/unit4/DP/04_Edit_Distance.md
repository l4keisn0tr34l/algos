# Edit distance (Levenshtein)
Minimum number of unit-cost insertions, deletions and replacements to convert X into Y.
## Derivation
dp[i][j] is the minimum cost to convert the first i source characters into the first j target characters.
Match: dp[i-1][j-1] (both endpoints handled without an edit).
Mismatch: 1+min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]). Deletion consumes a source character; insertion accounts for a target character without consuming a source character; replacement consumes both. Add one for the operation. Min because fewer edits are better.
Base: dp[i][0]=i deletions; dp[0][j]=j insertions.
```text
EditDistance(X, Y, m, n):

    // Delete i characters to reach an empty string
    for i = 0 to m:
        dp[i][0] = i

    // Insert j characters into an empty string
    for j = 0 to n:
        dp[0][j] = j

    // Consider every pair of characters
    for i = 1 to m:
        for j = 1 to n:

            // Do the characters already match?
            if X[i] == Y[j]:
                dp[i][j] = dp[i-1][j-1]

            else:

                // Choose the cheapest edit and add 1
                dp[i][j] = 1 + min(
                    dp[i-1][j],      // Deletion
                    dp[i][j-1],      // Insertion
                    dp[i-1][j-1]     // Replacement
                )

    return dp[m][n]
```
## Dry run CAT -> CUT
|X/Y|empty|C|U|T|
|---|---|---|---|---|
|empty|0|1|2|3|
|C|1|0|1|2|
|A|2|1|1|2|
|T|3|2|2|1|
dp[2][2]=1+min(1,1,0)=1; replace A by U. dp[3][3]=dp[2][2]=1 because T matches. Time Theta(mn) and space Theta(mn), two rows suffice for distance only. Do not add one for a match or initialize all boundaries to zero.
