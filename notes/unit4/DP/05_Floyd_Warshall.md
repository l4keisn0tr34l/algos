# Floyd–Warshall
Find shortest distances between every ordered pair of vertices. Negative edges allowed; finite answers require absence of relevant negative cycles.
## Derivation
D^k[i,j] is the shortest distance using only vertices 1..k as internal vertices. Either avoid k (old distance) or travel from i to k and then k to j (sum of previous distances). Therefore D^k[i,j]=min(D^(k-1)[i,j], D^(k-1)[i,k]+D^(k-1)[k,j]). In-place update is valid when no negative cycles exist: row/column k do not improve through k because D[k,k]=0.
Initial matrix: diagonal zero (or a negative self-loop if present), direct edge weights, infinity for missing edges.
```text
FloydWarshall(D, n):

    // Select an intermediate vertex
    for k = 1 to n:

        // Select a starting vertex
        for i = 1 to n:

            // Select a destination vertex
            for j = 1 to n:

                // Is travelling through k shorter?
                D[i][j] = min(
                    D[i][j],
                    D[i][k] + D[k][j]
                )

    return D
```
## Dry run
Directed edges A->B=3, A->C=8, B->C=2, C->D=1, D->A=4. Rows/columns A,B,C,D.
```text
Initial       k=A          k=B          k=C          k=D
0 3 8 ∞       0 3 8 ∞      0 3 5 ∞      0 3 5 6      0 3 5 6
∞ 0 2 ∞       ∞ 0 2 ∞      ∞ 0 2 ∞      ∞ 0 2 3      7 0 2 3
∞ ∞ 0 1       ∞ ∞ 0 1      ∞ ∞ 0 1      ∞ ∞ 0 1      5 8 0 1
4 ∞ ∞ 0       4 7 12 0     4 7 9 0      4 7 9 0      4 7 9 0
```
k=A: D[D,B]=min(infinity,4+3)=7. k=B: D[A,C]=min(8,3+2)=5. k=C: D[A,D]=5+1=6. k=D: D[B,A]=3+4=7.
The whole matrix is the answer. k must be outermost so all previous permitted intermediate paths are ready. Three n-sized loops give Theta(n³) time. Matrix storage Theta(n²); extra space O(1) in place. Negative diagonal detects a negative cycle; pairs able to traverse it have unbounded-below distance.

Use mathematical infinity: infinity plus a finite number is infinity. In actual code with a finite sentinel, guard against missing paths.

Use mathematical infinity: infinity plus a finite number is infinity. In actual code with a finite sentinel, guard against missing paths.

Use mathematical infinity: infinity plus a finite number is infinity. In actual code with a finite sentinel, guard against missing paths.
