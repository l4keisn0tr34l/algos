# Unit IV Python Practice

Dynamic programming and backtracking practice based on the Unit IV syllabus.
Same format as Units II and III:

```text
dp/
  problems/   # TODO practice files with runnable assertions
  solutions/  # completed reference solutions
backtracking/
  problems/   # TODO practice files with runnable assertions
  solutions/  # completed reference solutions
```

## Problem List

| # | File | Approach |
|---|---|---|
| 1 | `01_rod_cutting_dp.py` | DP: best revenue for each length |
| 2 | `02_floyd_warshall.py` | DP: all-pairs shortest paths |
| 3 | `03_matrix_chain_multiplication.py` | Interval DP: minimum multiplication cost |
| 4 | `04_travelling_salesman_dp.py` | Bitmask DP: minimum tour cost |
| 5 | `05_longest_common_subsequence.py` | String DP: subsequence length |
| 6 | `06_edit_distance.py` | String DP: minimum edit operations |
| 7 | `07_01_knapsack_dp.py` | DP: items and capacity |
| 8 | `08_n_queens.py` | Backtracking: includes the 8-queen problem |
| 9 | `09_01_knapsack_backtracking.py` | Backtracking: include/exclude items |
| 10 | `10_rod_cutting_backtracking.py` | Backtracking: enumerate cuts |

Matrix multiplication here means **matrix-chain multiplication**, the DP
parenthesization problem, rather than Strassen's algorithm from Unit II.
Knapsack and rod cutting have both DP and backtracking versions for comparison.

## Reading the Formulas in the Reference Solutions

- The [matrix-chain notes](../../notes/unit4/dp/04_matrix_chain_multiplication.md) label matrices from 1. The practice array labels them from 0. Subtract 1 from each matrix endpoint in the notes. A zero-based matrix `i` has shape `dims[i] × dims[i+1]`, so splitting after `k` multiplies result shapes `dims[i] × dims[k+1]` and `dims[k+1] × dims[j+1]`. For `dims = [10, 30, 5, 60]` and a split after zero-based `k = 1`, the last multiplication takes `dims[0]·dims[2]·dims[3] = 10·5·60 = 3000` operations.
- The [TSP notes](../../notes/unit4/dp/10_travelling_salesman.md) derive both the cost already paid and the remaining-cost formulation used by the memoized practice solution.
- The [Floyd–Warshall notes](../../notes/unit4/dp/09_floyd_warshall.md) update a supplied matrix. The practice solution copies each row to preserve its input, adding `V²` copied entries. It returns `None` if any diagonal is negative because that signals a negative cycle.
- The [N-Queens notes](../../notes/unit4/backtracking/06_n_queens.md) use array indices for the diagonals. The practice solution uses sets that accept negative keys, so it can store the raw `row-col` without shifting it. The practice solution counts the empty board as one placement when `n = 0`.
- The [backtracking notes](../../notes/unit4/backtracking/05_backtracking.md) derive the rod-cutting search and compare it with the DP that reuses equal remaining lengths.

## How to Use

1. Read a prompt in `dp/problems/` or `backtracking/problems/` and implement the TODO function.
2. Identify the state, choices, and base case before coding.
3. Run the file (the assertions fail until you implement it):

   ```bash
   python3 python/unit4/dp/problems/01_rod_cutting_dp.py
   ```

4. Compare with the matching file in that topic's `solutions/` only after attempting it:

   ```bash
   python3 python/unit4/dp/solutions/01_rod_cutting_dp.py
   ```

5. For backtracking, identify infeasible choices and the state to undo. Compare
   repeated subproblems in rod cutting/knapsack with their DP versions.

Run all reference solution tests from the repository root:

```bash
for file in python/unit4/{dp,backtracking}/solutions/*.py; do
    python3 "$file" || break
done
```

Each file documents its input assumptions and expected time/space complexity.
Inputs are assumed to satisfy those contracts; validation is not the exercise.
