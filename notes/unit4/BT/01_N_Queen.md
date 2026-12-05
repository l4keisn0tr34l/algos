# N-Queen (including 8-Queen)
Place N queens on an N×N board with no same row, column or diagonal. Place one queen per row, storing Q[row]=column.
## Safety formula
For candidate (k,c) and previous (i,Q[i]), same column iff Q[i]=c. Same diagonal iff abs(i-k)=abs(Q[i]-c), since a diagonal changes row and column by equal magnitudes. No same-row test is required because one queen is placed per row.
```text
Place(k,c):
    // Compare with every earlier queen
    for i=1 to k-1:
        // Reject if both queens occupy the same column
        if Q[i]==c: return false
        // Reject if both queens lie on either diagonal
        if abs(Q[i]-c)==abs(i-k): return false
    return true

NQueen(k,n):
    // Try every column in the current row
    for c=1 to n:
        // Can we place a queen without attacking previous queens?
        if Place(k,c):
            Q[k]=c
            // Have we successfully placed all queens?
            if k==n:
                print Q
            else:
                // Explore placements for the next row
                NQueen(k+1,n)
            // Undo this placement before trying another column
            Q[k]=0
```
Initial call NQueen(1,8). Q[k]=0 is optional here because future placements overwrite it and Place reads earlier rows only.
## Dry run for 4 queens
[] -> [1] -> [1,3] dead end; backtrack -> [1,4] -> [1,4,2] dead end; backtrack to root -> [2] -> [2,4] -> [2,4,1] -> [2,4,1,3] solution. Continue to find [3,1,4,2].
```text
. Q . .
. . . Q
Q . . .
. . Q .
```
One 8-queen solution is [1,5,8,6,3,7,2,4]. There are 92 solutions. For this exact pseudocode, calls by row are 1,8,42,140,344,568,550,312 = 1965 calls, and 15720 Place tests. Maximum NQueen stack depth is 8.
Complexity: at most N! complete column permutations, O(N!) search-tree nodes. The displayed implementation scans N columns per node and safety checks cost O(N), so O(N² N!) is a conservative time bound; O(N!) is the usual search-tree bound with efficient unused-column iteration and constant-time safety checks. O(N) auxiliary space excluding output.
