# String Interleaving — 2024 Q6, 10 marks

Merge(i,j) asks whether prefixes X[1..i] and Y[1..j] form Z[1..i+j] preserving order. The last character must come from X or Y. If it comes from X, X[i] must equal Z[i+j] AND Merge(i-1,j) must be true. Analogously for Y. OR combines the two possible decisions. Empty prefixes merge to empty.

## Pseudocode

```text
Merge(i, j):

    // Have I successfully matched both strings?
    if i == 0 AND j == 0:
        return true

    // Can the last character come from X?
    fromX = false
    if i > 0 AND X[i] == Z[i+j]:
        fromX = Merge(i-1, j)

    // Can the last character come from Y?
    fromY = false
    if j > 0 AND Y[j] == Z[i+j]:
        fromY = Merge(i, j-1)

    // Either valid possibility is sufficient
    return fromX OR fromY
```

## Dry run and complexity

First check length(Z)==length(X)+length(Y); otherwise false. Call Merge(length(X),length(Y)). Example AB, CD, ACBD: Merge(2,2) -> (2,1) -> (1,1) -> (1,0) -> (0,0), returning true. Time O(2^(m+n)) loose upper bound; space O(m+n). Memoization gives O(mn) time and table space. The exam asks for the recursive version.
