# 0/1 knapsack using backtracking
Same problem as DP, but explore include/exclude decisions directly. W is total capacity; w is occupied weight (not remaining capacity), p is accumulated profit, i is next item. Assume nonnegative weights.
## Derive recursive calls
Include: Knapsack(i+1,w+weight[i],p+profit[i]). Move to next item, gain weight and profit. Exclude: Knapsack(i+1,w,p). Both advance i because each item is decided once. Prune if w>W; adding future items cannot repair overweight. If i>n, all decisions are complete, so update the best feasible profit.
```text
Knapsack(i,w,p):
    // Is my bag overweight?
    if w>W:
        return
    // Have I considered every item?
    if i>n:
        bestProfit=max(bestProfit,p)
        return
    // Explore everything that happens if I take this item
    Knapsack(i+1,w+weight[i],p+profit[i])
    // Explore everything that happens if I don't take it
    Knapsack(i+1,w,p)

bestProfit=0    // Shared variable across all calls
Knapsack(1,0,0) // Start with item 1 and empty bag
print bestProfit
```
The first call finishes before the second begins. Parameters are passed by value: the parent retains its original w,p, so explicit undo is unnecessary. Check overweight BEFORE checking the terminal condition, otherwise invalid selections could update the best.
## Dry run W=5; A=(2,12), B=(3,20), C=(4,25)
```text
K(1,0,0)
  +A K(2,2,12)
    +B K(3,5,32)
      +C K(4,9,57) PRUNE
      -C K(4,5,32) best=32
    -B K(3,2,12)
      +C K(4,6,37) PRUNE
      -C K(4,2,12) best=32
  -A K(2,0,0)
    +B K(3,3,20)
      +C K(4,7,45) PRUNE
      -C K(4,3,20) best=32
    -B K(3,0,0)
      +C K(4,4,25) best=32
      -C K(4,0,0) best=32
```
15 calls including root. Optimal A+B, profit 32. Each level makes two choices, so at most 1+2+...+2^n=2^(n+1)-1 nodes. Worst time O(2^n), space O(n) stack. Basic version prunes infeasible states only; branch and bound additionally prunes using an optimistic objective bound.
