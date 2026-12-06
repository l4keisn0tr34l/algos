# Longest common subsequence
A subsequence preserves order but need not be contiguous. Find the maximum length common to X and Y.
## Derivation
dp[i][j] is the LCS length of prefixes X[1..i] and Y[1..j]. If their last characters match, an optimal LCS can end with that character: remove both endpoints, solve the smaller prefixes, and add one. If they differ, at least one endpoint is unused in any common subsequence alignment; try dropping either and take the larger answer. Dropping both is unnecessary and may lose a match.
Match: dp[i][j]=1+dp[i-1][j-1]. Mismatch: dp[i][j]=max(dp[i-1][j],dp[i][j-1]). Empty prefix gives zero.
```text
LCS(X, Y, m, n):

    // LCS with an empty string is zero
    for i = 0 to m:
        dp[i][0] = 0

    for j = 0 to n:
        dp[0][j] = 0

    // Compare every pair of prefix endpoints
    for i = 1 to m:
        for j = 1 to n:

            // Do the characters match?
            if X[i] == Y[j]:

                // Count the match and move diagonally
                dp[i][j] = 1 + dp[i-1][j-1]

            else:

                // Ignore either character; keep longer LCS
                dp[i][j] = max(
                    dp[i-1][j],
                    dp[i][j-1]
                )

    return dp[m][n]
```
## Dry run: ABCD vs ACBD
|X/Y|empty|A|C|B|D|
|---|---|---|---|---|---|
|empty|0|0|0|0|0|
|A|0|1|1|1|1|
|B|0|1|1|2|2|
|C|0|1|2|2|2|
|D|0|1|2|2|3|
dp[2][3]=1+dp[1][2]=2 (B matches B). dp[3][3]=max(2,2)=2 (C differs from B).
```text
PrintLCS(X, Y, dp, m, n):

    // Start from the bottom-right cell
    i = m
    j = n
    result = ""

    while i > 0 AND j > 0:

        // Record matches and move diagonally
        if X[i] == Y[j]:
            result = result + X[i]
            i = i - 1
            j = j - 1

        // Otherwise move towards the larger value
        else if dp[i-1][j] >= dp[i][j-1]:
            i = i - 1
        else:
            j = j - 1

    // Matches were collected backwards
    return reverse(result)
```
Trace (4,4) D -> (3,3) up -> (2,3) B -> (1,2) left -> (1,1) A. Reverse DBA to ABD; ACD also valid.
Time Theta(mn), space Theta(mn); two rows suffice for length only. Keep the DP table accessible for PrintLCS. Reconstruction takes O(m+n) with an appendable buffer.
