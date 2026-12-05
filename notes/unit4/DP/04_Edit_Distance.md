# Edit distance (Levenshtein)
Minimum number of unit-cost insertions, deletions and replacements to convert X into Y.
## Derivation
E[i,j] is the minimum cost to convert the first i source characters into the first j target characters.
Match: E[i-1,j-1] (both endpoints handled without an edit).
Mismatch: 1+min(E[i-1,j], E[i,j-1], E[i-1,j-1]). Deletion consumes a source character; insertion accounts for a target character without consuming a source character; replacement consumes both. Add one for the operation. Min because fewer edits are better.
Base: E[i,0]=i deletions; E[0,j]=j insertions.
```text
EditDistance(X,Y,m,n):
    // Delete all source characters to reach empty target
    for i = 0 to m: E[i,0] = i
    // Insert all target characters from empty source
    for j = 0 to n: E[0,j] = j
    for i = 1 to m:
        for j = 1 to n:
            // Matching endpoints need no operation
            if X[i]==Y[j]:
                E[i,j]=E[i-1,j-1]
            else:
                // Try deleting, inserting or replacing
                deletion=1+E[i-1,j]
                insertion=1+E[i,j-1]
                replacement=1+E[i-1,j-1]
                // Keep the cheapest complete transformation
                E[i,j]=min(deletion,insertion,replacement)
    return E[m,n]
```
## Dry run CAT -> CUT
|X/Y|empty|C|U|T|
|---|---|---|---|---|
|empty|0|1|2|3|
|C|1|0|1|2|
|A|2|1|1|2|
|T|3|2|2|1|
E[2,2]=1+min(1,1,0)=1; replace A by U. E[3,3]=E[2,2]=1 because T matches. Time Theta(mn) and space Theta(mn), two rows suffice for distance only. Do not add one for a match or initialize all boundaries to zero.
