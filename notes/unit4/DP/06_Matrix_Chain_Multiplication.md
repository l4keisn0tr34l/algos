# Matrix chain multiplication
Find the cheapest parenthesization, not the matrix product itself. Multiplying a p×q matrix by q×r produces p×r entries each needing q scalar multiplications, so cost=pqr.
## Derivation
Dimension array p[0..n]: A_i has dimensions p[i-1] × p[i]. m[i][j] is minimum cost for matrices i through j. Split after k (i<=k<j). Left chain costs m[i][k] and produces p[i-1]×p[k]; right costs m[k+1][j] and produces p[k]×p[j]. Multiply results for p[i-1]*p[k]*p[j]. Minimize sum of all three costs over k. m[i][i]=0 since a single matrix needs no multiplication.
```text
MatrixChain(p, n):

    // A single matrix needs no multiplication
    for i = 1 to n:
        m[i][i] = 0

    // Consider chains of increasing length
    for L = 2 to n:

        // Choose the starting matrix
        for i = 1 to n-L+1:

            // Calculate the ending matrix
            j = i + L - 1

            // Initialize the minimum cost
            m[i][j] = INFINITY

            // Try every possible split
            for k = i to j-1:

                // Left cost + right cost + combining cost
                cost = m[i][k]
                     + m[k+1][j]
                     + p[i-1]*p[k]*p[j]

                // Have we found a cheaper split?
                if cost < m[i][j]:
                    m[i][j] = cost
                    split[i][j] = k

    return m[1][n]
```
Why j=i+L-1? L=j-i+1. Why i<=n-L+1? j must not exceed n. k cannot equal j because the right chain would be empty.
## Dry run p=[10,20,30,40,30]
Length 2: M12=6000, M23=24000, M34=36000.
Length 3: M13=min(0+24000+8000,6000+0+12000)=18000. M24=min(0+36000+18000,24000+0+24000)=48000.
Length 4: M14=min(0+48000+6000,6000+36000+9000,18000+0+12000)=30000.
|i/j|1|2|3|4|
|---|---|---|---|---|
|1|0|6000|18000|30000|
|2|—|0|24000|48000|
|3|—|—|0|36000|
|4|—|—|—|0|
```text
Parenthesize(i,j):
    // A single matrix is a leaf
    if i==j: return A_i
    // Recover the best split and recursively format each side
    k=split[i,j]
    return '(' + Parenthesize(i,k) + Parenthesize(k+1,j) + ')'
```
Optimal order (((A1 A2) A3) A4). Time sum over L=2..n of (n-L+1)(L-1)=n(n-1)(n+1)/6 = Theta(n³). Space Theta(n²). Fill by increasing chain length, not ordinary row order.
