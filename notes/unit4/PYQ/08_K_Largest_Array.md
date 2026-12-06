# K largest elements — 2023 Q1(a), 6 marks

Maintain a min-heap of k selected values. Its root is the weakest selected value. Replace it when a larger element arrives; this preserves the k largest values seen so far. Assume 1 <= k <= n.

## Pseudocode

```text
KLargest(A, n, k):

    // Build a min-heap from the first k elements
    H = BuildMinHeap(A[1..k])

    // Examine the remaining elements
    for i = k+1 to n:

        // Is this larger than our smallest selection?
        if A[i] > FindMin(H):

            // Remove the smallest selected element
            ExtractMin(H)

            // Replace it with the larger element
            Insert(H, A[i])

    // Heap contains the k largest values
    return H
```

## Dry run and complexity

PYQ A=[10,5,90,3,15,70,20], k=4. Heap contents (unordered): {3,5,10,90} -> {5,10,15,90} -> {10,15,70,90} -> {15,20,70,90}. ExtractMin repeatedly if sorted output required. Time O(k+(n-k)log k) for k>=2; sorted output adds O(k log k). Space O(k).
