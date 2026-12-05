# 10 — 0/1 Knapsack using Dynamic Programming

## Problem

Given items with weights and values, and capacity `W`, maximize value. Each item can either be taken fully or not taken.

## DP State

```text
C[i][w] = maximum value using first i items with capacity w
```

## Recurrence

`n` counts the items. The row index `i` counts how many items are available, and column index `w` is a weight limit from 0 through `W`. The entry stores **value**. Here `wt[i]` and `val[i]` are the weight and value of the current item, numbered from 1.

To fill a cell, first ask what the bag could earn without item `i`. There are `i-1` earlier choices and the whole capacity is still available, giving `C[i-1][w]`. Taking the item is possible only if `wt[i] <= w`. Its weight leaves `w-wt[i]` for the earlier items, and its value adds `val[i]` to the value of those items. The take candidate also reads row `i-1` so it cannot reuse the current item. Every feasible selection either takes or skips the item, so keep the larger feasible value.

Initialize row 0 to zero and fill rows in increasing item order so both lookups are ready. For positive weights, column 0 also stays zero. For example, if item 1 weighs 2 and earns 3 and item 2 weighs 3 and earns 4, at capacity 5 skipping item 2 gives `C[1][5] = 3`. Taking it gives `4 + C[1][5-3] = 4 + 3 = 7`. Write 7 and mark the take decision. The original problem's value is `C[n][W]`.

If item `i` has weight `wt[i]` and value `val[i]`:

```text
if wt[i] > w:
    C[i][w] = C[i-1][w]
else:
    C[i][w] = max(C[i-1][w], val[i] + C[i-1][w - wt[i]])
```

## Keep Table

```text
Keep[i][w] = 1 if item i is included
Keep[i][w] = 0 otherwise
```

Keep the better choice in each cell. On a tie, store 0 if your convention is to skip. Trace from the final cell. A 1 reduces the remaining capacity by the item’s weight because tracing undoes that choice; either flag moves one row up because the current item has been decided.

## Complexity

```text
Time: O(nW)
Space: O(nW)
```

Each table has `(n+1)(W+1)` cells. Each cell requires constant work, and storing the choice adds just one flag per cell. For positive `n` and `W`, these counts give the stated time and space. Traceback moves up one row per step, taking at most `n` steps.

## Finding selected items

Start from:

```text
i = n, w = W
```

If `Keep[i][w] == 1`, item `i` is selected. Then:

```text
w = w - wt[i]
i = i - 1
```

Otherwise:

```text
i = i - 1
```
