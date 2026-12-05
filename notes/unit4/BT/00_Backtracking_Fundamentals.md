# Backtracking fundamentals
Explore choices depth-first. Reject partial states that cannot produce a valid solution. Undo a choice before exploring another. A state-space tree represents decisions; promising nodes may lead to solutions; pruning skips descendants of impossible states.
```text
Backtrack(state):
    // If every required decision is complete, report the answer
    if state is a complete valid solution:
        print state
        return
    // Explore each choice separately
    for each possible choice:
        // Reject choices that violate constraints
        if choice is promising:
            make choice
            // Explore all continuations of this choice
            Backtrack(updated state)
            // Restore the parent state before trying the next choice
            undo choice
```
Example: generate length-3 binary strings without adjacent ones. DFS starts empty -> 0 -> 00 -> 000, then 001; next 01 -> 010, reject 011; then 10 -> 100,101; reject 11 and all descendants. Valid outputs 000,001,010,100,101.
Unlike DP, basic backtracking does not cache equivalent states. Worst-case time depends on search tree size; depth-first auxiliary space usually depends on depth and stored state. Pruning constraints must be safe: never discard a branch that might contain a required solution.
