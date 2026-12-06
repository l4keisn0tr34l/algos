# DAA exam notes — revised

Use 1-based item/string indices unless noted; MCM dimensions use p[0..n]. Pseudocode is deliberately the familiar exam version, not an optimized rewrite. DP tables used by reconstruction must remain accessible. Recursion variables passed by value unless a shared list or global best is explicitly used.

PYQ references are from daa25_24_23endsems.pdf (2025 CS205, 2024 CS205, 2023 CO208). The TSP LC example is illustrative because the scanned graph has a crossed-out marking.

## DP

- [Dynamic programming fundamentals](DP/00_DP_Fundamentals.md)
- [Rod cutting](DP/01_Rod_Cutting.md)
- [0/1 knapsack (DP)](DP/02_01_Knapsack.md)
- [Longest common subsequence](DP/03_LCS.md)
- [Edit distance (Levenshtein)](DP/04_Edit_Distance.md)
- [Floyd–Warshall](DP/05_Floyd_Warshall.md)
- [Matrix chain multiplication](DP/06_Matrix_Chain_Multiplication.md)
- [Travelling salesman (subset DP)](DP/07_Travelling_Salesman.md)

## BT

- [Backtracking fundamentals](BT/00_Backtracking_Fundamentals.md)
- [N-Queen (including 8-Queen)](BT/01_N_Queen.md)
- [0/1 knapsack using backtracking](BT/02_01_Knapsack_Backtracking.md)
- [Rod Cutting using recursive backtracking](BT/03_Rod_Cutting.md)
- [Edit Distance using recursive backtracking](BT/04_Edit_Distance.md)

## PYQ

- [Subset Sum — 2025 Q6(a), 8 marks](PYQ/01_Subset_Sum.md)
- [Coin Change — 2023 Q6(a), 8 marks](PYQ/02_Coin_Change.md)
- [String Interleaving — 2024 Q6, 10 marks](PYQ/03_String_Interleaving.md)
- [Divide and Conquer Min/Max — 2024 Q7(b), 2025 Q4(b)](PYQ/04_Divide_Conquer_MinMax.md)
- [Tower of Hanoi — 2025 Q2(a), 6 marks](PYQ/05_Tower_of_Hanoi.md)
- [Topological Sort — 2024 Q3, 10 marks](PYQ/06_Topological_Sort.md)
- [Disjoint Sets — 2024 Q5(a), 6 marks](PYQ/07_Disjoint_Sets.md)
- [K largest elements — 2023 Q1(a), 6 marks](PYQ/08_K_Largest_Array.md)
- [Kth largest in existing max-heap — 2025 Q5(b), 2 marks](PYQ/09_Kth_Largest_MaxHeap.md)
- [Knapsack Branch and Bound — 2024 Q4, 10 marks](PYQ/10_Knapsack_Branch_and_Bound.md)
- [TSP LC Branch and Bound — 2023 Q5, 10 marks](PYQ/11_TSP_Branch_and_Bound.md)
