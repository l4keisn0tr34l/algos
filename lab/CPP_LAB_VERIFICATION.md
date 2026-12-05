# C++ Lab Verification

Name: Aarnav Nim  
Roll number: 25/CS/006  
Submitted to: Dr. Manoj Kumar

All 12 experiments compile with C++17 and pass the checks below. The practical PDF uses the exact C++ source files listed here and captured output from real executions.

| Experiment | C++ source | Execution checks |
| --- | --- | --- |
| 1 | [01_execution_time_measurement.cpp](implementations/01_execution_time_measurement.cpp) | 1 |
| 2 | [02_iterative_merge_sort.cpp](implementations/02_iterative_merge_sort.cpp) | 27 |
| 3 | [03_random_weighted_graph.cpp](implementations/03_random_weighted_graph.cpp) | 8 |
| 4 | [04_minheap_priority_queue.cpp](implementations/04_minheap_priority_queue.cpp) | 26 |
| 5 | [05_mst_kruskal_prim.cpp](implementations/05_mst_kruskal_prim.cpp) | 17 |
| 6 | [06_dijkstra.cpp](implementations/06_dijkstra.cpp) | 26 |
| 7 | [07_huffman_coding.cpp](implementations/07_huffman_coding.cpp) | 2 |
| 8 | [08_optimal_merge_pattern.cpp](implementations/08_optimal_merge_pattern.cpp) | 14 |
| 9 | [09_fractional_knapsack.cpp](implementations/09_fractional_knapsack.cpp) | 16 |
| 10 | [knapsack using dynamic.cpp](implementations/knapsack%20using%20dynamic.cpp) | 29 |
| 11 | [lcs.cpp](implementations/lcs.cpp) | 22 |
| 12 | [matrix chain.cpp](implementations/matrix%20chain.cpp) | 21 |

Total: **209 execution checks**, using random seed 20261123 for repeatable test cases. All source files compile without diagnostics using `g++ -std=c++17 -O0 -Wall -Wextra -pedantic -Werror`.

The checks compare sorting with sorted arrays, heap operations with sorted removal order, graph representations for symmetry/edge counts, both MST algorithms with exhaustive spanning-tree costs, Dijkstra with all-pairs shortest paths, Huffman prefix codes and weighted length, and small greedy/DP answers with exhaustive solutions. They include invalid sizes and boundary sizes for the DP arrays.

## Requirements in the supplied screenshot

- 7: Huffman coding uses a min heap, constructs the tree, and prints codes and average code length.
- 8: Optimal Merge Pattern has a C++ implementation and prints merge steps and minimum total cost.
- 9: Fractional Knapsack prints the maximum profit.
- 10: 0/1 Knapsack prints C[][] and Keep[][] before maximum profit and selected items.
- 11: LCS prints the length table and direction table before its LCS and length.
- 12: Matrix Chain Multiplication prints its DP cost table and minimum multiplication count.

## Simple implementation choices

Basic arrays, loops and functions are used for sorting, graph representations, heaps, MST and DP. Optimal Merge Pattern uses the standard C++ min-priority queue. Prim uses an adjacency matrix and minimum-key arrays. This is the standard O(V^2) form, rather than the adjacency-list/priority-queue variant suggested by the older study checklist.

Programs 1, 5 and 7 use fixed demonstration inputs; the other programs accept keyboard input. Program 1 compares three input sizes. Runtime measurements and random graphs can vary between executions. Vertex numbers are zero-based; zero in a graph matrix means no edge. Strings are single words of at most 100 characters. Array/input limits are stated in each program.

The PDF leaves experiment dates and signatures blank because the complete execution dates were not supplied. No course code has been invented.
