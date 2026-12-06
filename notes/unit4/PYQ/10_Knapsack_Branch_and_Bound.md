# Knapsack Branch and Bound — 2024 Q4, 10 marks

Sort positive-weight items by decreasing profit/weight (assume nonnegative profits). A node stores level (last decided item), weight, profit and bound. Bound is current profit plus fractional-knapsack profit on remaining items. It is optimistic because fractions relax the 0/1 constraint. Prune when bound <= bestProfit. FIFO uses a queue; LC uses a max-priority queue (equivalent to least negative bound).

## Pseudocode

```text
Bound(node):

    // Is this selection already overweight?
    if node.weight > W:
        return -INFINITY

    // Start with profit already earned
    bound = node.profit
    remaining = W - node.weight
    j = node.level + 1

    // Take complete items while they fit
    while j <= n AND weight[j] <= remaining:
        bound = bound + profit[j]
        remaining = remaining - weight[j]
        j = j + 1

    // Take a fraction only for the upper bound
    if j <= n:
        bound = bound + remaining * profit[j]/weight[j]

    return bound

KnapsackBB(items, n, W):

    // Sort items for fractional bounding
    sort items by decreasing profit/weight
    bestProfit = 0

    // Start with the empty bag
    root = (level=0, weight=0, profit=0)
    root.bound = Bound(root)
    Q = empty max-priority queue
    insert(Q, root)

    while Q is not empty:

        // Pick the most promising live node
        u = extractMax(Q)

        // Can this branch improve our answer?
        if u.bound <= bestProfit:
            continue

        // Have all items been considered?
        if u.level == n:
            continue

        // Identify the next undecided item
        i = u.level + 1

        // Create the branch that takes this item
        include = (i, u.weight + weight[i],
                      u.profit + profit[i])

        // Create the branch that skips this item
        exclude = (i, u.weight, u.profit)

        for each child in [include, exclude]:

            // Reject overweight selections
            if child.weight <= W:

                // Record actual feasible profit
                bestProfit = max(bestProfit, child.profit)

                // Calculate maximum potential
                child.bound = Bound(child)

                // Explore only promising branches
                if child.bound > bestProfit:
                    insert(Q, child)

    return bestProfit
```

## Dry run and complexity

PYQ W=10, profits [40,42,25,9], weights [4,7,5,3]. Ratios 10,6,5,3. Root bound=40+6*6=76. Include 1: (w=4,p=40,UB=76); exclude 1: UB=42+3*5=57. LC expands include 1. Include 2 overweight (11); exclude 2 gives UB=40+25+1*3=68. Expand this node: include 3 gives (9,65,68), so bestProfit=65; exclude 3 gives bound 49, prune. Expand (9,65,68): include 4 overweight; exclude 4 gives 65. Remaining bound 57 cannot beat 65. Answer 65, items 1 and 3.

FIFO version: use ordinary queue Q, dequeue instead of extractMax, enqueue instead of insert. Same bound and pruning; order differs. FIFO expands the root, +1, -1 before +1,-2; its -1 children have at most 57 potential. Final optimum is unchanged. Time O(n*2^n), space O(2^n) for constant-size nodes.
