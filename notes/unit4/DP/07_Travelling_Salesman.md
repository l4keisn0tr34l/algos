# Travelling salesman (subset DP)
Start at A, visit every other city once, return to A, minimize cost.
## Derivation
G(i,S) is minimum remaining cost from current city i, visiting every city in unvisited set S, then returning to A. Choose next city j in S. Travel costs C[i,j]; current city becomes j; remove j from S to avoid revisits. Add G(j,S minus {j}), try all possible next cities and take minimum. Base G(i,empty)=C[i,A] because you still have to return home.
```text
TSP(i, S):

    // Are there no cities left to visit?
    if S is empty:
        return C[i][start]

    // Have I already solved this subproblem?
    if dp[i][S] exists:
        return dp[i][S]

    // Initialize the minimum travelling cost
    dp[i][S] = INFINITY

    // Try every remaining city
    for each city j in S:

        // Travel to j and finish the remaining journey
        cost = C[i][j] + TSP(j, S - {j})

        // Keep the cheapest journey
        dp[i][S] = min(dp[i][S], cost)

    return dp[i][S]
```
Initial call TSP(A,all cities except A). Use a bitmask for S: B=1,C=2,D=4, so {B,D}=5. Bottom-up alternative fills in increasing set size.
## Dry run
|From/to|A|B|C|D|
|---|---|---|---|---|
|A|0|10|15|20|
|B|10|0|35|25|
|C|15|35|0|30|
|D|20|25|30|0|
|Current / remaining|empty|B|C|D|BC|BD|CD|BCD|
|---|---|---|---|---|---|---|---|---|
|B|10|—|50|45|—|—|70|—|
|C|15|45|—|50|—|65|—|—|
|D|20|35|45|—|75|—|—|—|
|A|—|—|—|—|—|—|—|80|
G(B,{C})=35+15=50. G(B,{C,D})=min(35+50,25+45)=70. G(C,{B,D})=min(35+45,30+35)=65. G(D,{B,C})=min(25+50,30+45)=75. Final=min(10+70,15+65,20+75)=80. Tour A-B-D-C-A (or reverse). Store winning next city to reconstruct.
At most n*2^n states and n choices per state, giving O(n²2^n) time and O(n2^n) space with constant-time bitmask operations in the usual model. Unlike shortest path, visited-set information is indispensable.
