# Longest common subsequence
A subsequence preserves order but need not be contiguous. Find the maximum length common to X and Y.
## Derivation
L[i,j] is the LCS length of prefixes X[1..i] and Y[1..j]. If their last characters match, an optimal LCS can end with that character: remove both endpoints, solve the smaller prefixes, and add one. If they differ, at least one endpoint is unused in any common subsequence alignment; try dropping either and take the larger answer. Dropping both is unnecessary and may lose a match.
Match: L[i,j]=1+L[i-1,j-1]. Mismatch: L[i,j]=max(L[i-1,j],L[i,j-1]). Empty prefix gives zero.
```text
LCS(X,Y,m,n):
    // Empty strings share no characters
    initialize L[0..m][0..n] to 0
    // Compare successively larger prefixes
    for i = 1 to m:
        for j = 1 to n:
            // Can the two final characters form a match?
            if X[i] == Y[j]:
                // Count that match plus the best earlier matches
                L[i,j] = 1 + L[i-1,j-1]
            else:
                // Try ignoring either endpoint, keep longer answer
                L[i,j] = max(L[i-1,j], L[i,j-1])
    return L[m,n]
```
## Dry run: ABCD vs ACBD
|X/Y|empty|A|C|B|D|
|---|---|---|---|---|---|
|empty|0|0|0|0|0|
|A|0|1|1|1|1|
|B|0|1|1|2|2|
|C|0|1|2|2|2|
|D|0|1|2|2|3|
L[2,3]=1+L[1,2]=2 (B matches B). L[3,3]=max(2,2)=2 (C differs from B).
```text
Reconstruct(X,Y,L,m,n):
    i=m; j=n; result=empty list
    // Trace from the complete prefixes toward empty prefixes
    while i>0 AND j>0:
        if X[i]==Y[j]:
            // Record the match, then consume both endpoints
            append X[i] to result
            i=i-1; j=j-1
        else if L[i-1,j]>=L[i,j-1]:
            // Dropping X's endpoint preserves the best length
            i=i-1
        else:
            // Drop Y's endpoint instead
            j=j-1
    // Matches were discovered backwards
    return reverse(result)
```
Trace (4,4) D -> (3,3) up -> (2,3) B -> (1,2) left -> (1,1) A. Reverse DBA to ABD; ACD also valid.
Time Theta(mn), space Theta(mn); two rows suffice for length only. Reconstruction O(m+n) using a list.
