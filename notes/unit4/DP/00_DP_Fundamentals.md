# Dynamic programming fundamentals
DP solves smaller states once and reuses their answers. A state describes all information necessary to solve the remaining problem. Optimal substructure means replacing an inferior subsolution with a better one improves (or preserves) the overall solution. Overlapping subproblems make caching useful.

## Example: Fibonacci
F(n)=F(n-1)+F(n-2), because each Fibonacci number is defined as the sum of its two predecessors. F(0)=0, F(1)=1.
```text
Fibonacci(n):
    // Handle the two smallest problems
    if n <= 1: return n
    // Reuse an answer already calculated
    if memo[n] exists: return memo[n]
    // Solve the two smaller problems and save their sum
    memo[n] = Fibonacci(n-1) + Fibonacci(n-2)
    return memo[n]
```
Bottom-up version:
```text
Fibonacci(n):
    if n <= 1: return n
    // Initialize known answers
    dp[0] = 0
    dp[1] = 1
    // Build larger answers from already solved states
    for i = 2 to n:
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]
```
Dry run: i=0,1,2,3,4,5 gives 0,1,1,2,3,5. Both versions use O(n) time and space; the iterative version can keep only two previous values, O(1) space.

Exam method: define state, derive recurrence, establish base cases, determine dependency order, identify final answer, derive complexity. Max problems can initialize to negative infinity; min problems to positive infinity. These are sentinel values, not actual answers.
