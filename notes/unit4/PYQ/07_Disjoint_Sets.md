# Disjoint Sets — 2024 Q5(a), 6 marks

Use the linked-list representation asked for in the paper. Every node points to its owning set; each set stores head, tail and size. FindSet returns the representative (head). Weighted union appends the smaller list to the larger to minimize pointer updates.

## Pseudocode

```text
MakeSet(x):

    // Create a set containing only x
    create new set S
    S.head = x
    S.tail = x
    S.size = 1
    x.next = NULL
    x.set = S

FindSet(x):

    // Return the representative of x's set
    return x.set.head

Union(x, y):

    // Find the sets containing both elements
    A = x.set
    B = y.set

    // Already in the same set?
    if A == B:
        return A

    // Ensure A is the larger set
    if A.size < B.size:
        swap(A, B)

    // Attach the smaller list to the larger
    A.tail.next = B.head

    // Update ownership of the smaller list
    current = B.head
    while current != NULL:
        current.set = A
        current = current.next

    // Update tail and size
    A.tail = B.tail
    A.size = A.size + B.size
    return A
```

## Dry run and complexity

PYQ lists [c,h,e,b] and [f,g,d]. FindSet(h)=c; FindSet(g)=f. Union(c,f) appends f,g,d and updates their three set pointers. Final [c,h,e,b,f,g,d], representative c. MakeSet and FindSet O(1); Union O(min(sizeA,sizeB)); n-1 weighted unions on singleton sets O(n log n) total. Kruskal adds an edge only when endpoints have different representatives.
