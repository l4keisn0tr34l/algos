# Tower of Hanoi — 2025 Q2(a), 6 marks

To move n disks from S to D using T, first move n-1 smaller disks to T, move disk n to D, then move n-1 disks from T to D. The rod roles change with each recursive call.

## Pseudocode

```text
Hanoi(n, S, D, T):

    // Are there no disks left to move?
    if n == 0:
        return

    // Move all smaller disks out of the way
    Hanoi(n-1, S, T, D)

    // Move the largest remaining disk
    print "Move disk", n, "from", S, "to", D

    // Move the smaller disks onto the largest disk
    Hanoi(n-1, T, D, S)
```

## Dry run and complexity

Call Hanoi(3,S,D,T). Moves: 1 S->D, 2 S->T, 1 D->T, 3 S->D, 1 T->S, 2 T->D, 1 S->D. Recurrence T(n)=2T(n-1)+1, T(0)=0. After k expansions: T(n)=2^k T(n-k)+2^k-1. Set k=n: 2^n-1 moves. Time O(2^n), space O(n).
