# Edit Distance using recursive backtracking

For prefixes of lengths i,j, matching endpoints require no edit. Otherwise try deletion (i-1,j), insertion (i,j-1), replacement (i-1,j-1). Each costs one. Take minimum. This is exhaustive recursive search, not memoized DP.

## Pseudocode

```text
EditDistance(X, Y, i, j):

    // Is the first string empty?
    if i == 0:
        return j

    // Is the second string empty?
    if j == 0:
        return i

    // Do the last characters already match?
    if X[i] == Y[j]:
        return EditDistance(X, Y, i-1, j-1)

    // Explore what happens if we delete
    deletion = EditDistance(X, Y, i-1, j)

    // Explore what happens if we insert
    insertion = EditDistance(X, Y, i, j-1)

    // Explore what happens if we replace
    replacement = EditDistance(X, Y, i-1, j-1)

    // Choose the cheapest operation and add 1
    return 1 + min(deletion, insertion, replacement)
```

## Dry run and complexity

Call EditDistance(X,Y,length(X),length(Y)). CAT -> CUT: ED(3,3) calls ED(2,2) because T matches. ED(2,2)=1+min(ED(1,2),ED(2,1),ED(1,1))=1+min(1,1,0)=1. Time O(3^(m+n)) loose upper bound; space O(m+n).
