# TSP LC Branch and Bound — 2023 Q5, 10 marks

Every tour has one outgoing and incoming edge per city. Subtract minimum finite entries from each row, then each column. Sum removed amounts is a lower bound because every tour must pay those amounts and reduced entries are nonnegative. For a chosen edge i->j, disable row i and column j, forbid j->start until all cities are visited. Child bound = parent bound + selected reduced edge cost + new reductions. Use reduced cost to avoid double-counting. The scanned PYQ graph has a crossed-out edge marking; this worked example is the clear four-city example from our lesson, not a claimed solution to the scanned graph.

## Pseudocode

```text
ReduceMatrix(M, n):

    // Track the cost removed from the matrix
    reduction = 0

    // Reduce every row
    for i = 1 to n:
        r = minimum finite value in row i
        if a finite minimum exists:
            reduction = reduction + r
            for j = 1 to n:
                if M[i][j] != INFINITY:
                    M[i][j] = M[i][j] - r

    // Reduce every column
    for j = 1 to n:
        c = minimum finite value in column j
        if a finite minimum exists:
            reduction = reduction + c
            for i = 1 to n:
                if M[i][j] != INFINITY:
                    M[i][j] = M[i][j] - c

    return reduction

TSP_BB(C, n, start):

    // No complete tour found yet
    bestCost = INFINITY

    // Reduce the original cost matrix
    root.matrix = copy of C
    root.bound = ReduceMatrix(root.matrix, n)
    root.path = [start]
    root.actualCost = 0
    Q = empty min-priority queue
    insert(Q, root)

    while Q is not empty:

        // Expand the least-cost live node
        u = extractMin(Q)
        if u.bound >= bestCost:
            continue

        // Current city is the last city in the path
        i = last element of u.path

        // Have all cities been visited?
        if length(u.path) == n:
            cost = u.actualCost + C[i][start]
            bestCost = min(bestCost, cost)
            continue

        // Try every remaining city
        for each unvisited city j:
            if u.matrix[i][j] == INFINITY:
                continue

            // Extend the path and actual cost
            child.path = u.path followed by j
            child.actualCost = u.actualCost + C[i][j]
            child.matrix = copy of u.matrix

            // Disable used outgoing and incoming edges
            set row i of child.matrix to INFINITY
            set column j of child.matrix to INFINITY

            // Prevent returning to start too early
            if length(child.path) < n:
                child.matrix[j][start] = INFINITY

            // Calculate the additional reduction
            r = ReduceMatrix(child.matrix, n)

            // Calculate the new lower bound
            child.bound = u.bound + u.matrix[i][j] + r

            // Save only promising branches
            if child.bound < bestCost:
                insert(Q, child)

    return bestCost
```

## Dry run and complexity

Input matrix (diagonal infinity):

| | A | B | C | D |
|---|---:|---:|---:|---:|
|A|∞|10|15|20|
|B|10|∞|35|25|
|C|15|35|∞|30|
|D|20|25|30|∞|

Row minima 10,10,15,20 sum to 55. Column minima after row reduction 0,0,5,10 sum to 15. Root bound=70.

| | A | B | C | D |
|---|---:|---:|---:|---:|
|A|∞|0|0|0|
|B|0|∞|20|5|
|C|0|20|∞|5|
|D|0|5|5|∞|

Choose A->B: disable row A, column B and B->A. Row B minimum 5, then column C minimum 5. Child bound=70+0+10=80. A->C also 80. A->D bound=75 (not 95; 95 is its cheapest complete tour). LC expands AD first; both its completions cost 95. The AB and AC branches can yield 80; optimal tour A->B->D->C->A =10+25+30+15=80. Once a complete tour of 80 is found, prune remaining bounds >=80. All-infinity rows/columns are skipped by reduction; if an active row/column is all infinity the branch can additionally be rejected as infeasible. Worst-case time O(n²*n!), plus priority-queue work within that bound; live-node memory can be factorial, each node storing O(n²) matrix entries.
