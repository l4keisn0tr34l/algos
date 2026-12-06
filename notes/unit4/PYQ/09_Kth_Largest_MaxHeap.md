# Kth largest in existing max-heap — 2025 Q5(b), 2 marks

A parent is at least as large as its descendants. Start with the root in a separate max-priority queue of heap indices. Whenever a candidate is removed, its children become candidates. The kth removal is the kth largest value. Assume 1 <= k <= n.

## Pseudocode

```text
KthLargest(H, n, k):

    // Store candidate heap indices
    Q = empty max-priority queue
    insert(Q, 1, priority=H[1])

    for count = 1 to k:

        // Get the largest remaining candidate
        i = extractMax(Q)

        // Have I reached the kth largest element?
        if count == k:
            return H[i]

        // Add its left child if it exists
        if 2*i <= n:
            insert(Q, 2*i, priority=H[2*i])

        // Add its right child if it exists
        if 2*i+1 <= n:
            insert(Q, 2*i+1, priority=H[2*i+1])
```

## Dry run and complexity

Example max heap [90,70,20,10,15,5,3], k=3. Remove 90; candidates 70,20. Remove 70; candidates 20,10,15. Remove 20: answer. Time O(k log k) for k>=2, O(1) for fixed k with respect to n. Space O(k). Original heap unchanged.
