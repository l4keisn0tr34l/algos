# Divide and Conquer Min/Max — 2024 Q7(b), 2025 Q4(b)

Divide into halves, recursively obtain each half’s minimum and maximum, then combine with min(minL,minR) and max(maxL,maxR). A two-element base case uses one comparison instead of two.

## Pseudocode

```text
MinMax(A, low, high):

    // Is there only one element?
    if low == high:
        return (A[low], A[low])

    // Are there exactly two elements?
    if high == low+1:
        if A[low] < A[high]:
            return (A[low], A[high])
        else:
            return (A[high], A[low])

    // Divide the array into two halves
    mid = floor((low+high)/2)

    // Solve both halves independently
    (minL, maxL) = MinMax(A, low, mid)
    (minR, maxR) = MinMax(A, mid+1, high)

    // Combine both answers
    minimum = min(minL, minR)
    maximum = max(maxL, maxR)

    return (minimum, maximum)
```

## Dry run and complexity

Call MinMax(A,1,n) for n>=1. 2024 array: [28,60,72,56,18,69,21,95,31,17,23,90,70,44,52,24]. Pair results: (28,60),(56,72),(18,69),(21,95),(17,31),(23,90),(44,70),(24,52). Groups of four: (28,72),(18,95),(17,90),(24,70). Groups of eight: (18,95),(17,90). Final (17,95). For powers of two n>=2, comparison recurrence T(n)=2T(n/2)+2, T(2)=1. Expanding gives 2^k T(n/2^k)+2(2^k-1). Set 2^k=n/2: T(n)=3n/2-2. For n=16: 22 comparisons. Time O(n), stack O(log n).
