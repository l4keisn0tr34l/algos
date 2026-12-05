"""Problem: Travelling Salesman (Bitmask DP)

Given a square cost matrix, start at city 0, visit every other city exactly
once, and return to 0. Return the minimum tour cost, or float('inf') if no
tour exists. Missing edges use float('inf'); directed costs are allowed.
For zero or one city return 0.

Example: [[0, 1, 9], [9, 0, 2], [3, 9, 0]] -> 6 (0 -> 1 -> 2 -> 0).
Expected complexity: O(n^2 * 2^n) time, O(n * 2^n) auxiliary space.
"""


def travelling_salesman(cost):
    # TODO: memoize (visited_mask, current_city); include the final return edge.
    pass


if __name__ == "__main__":
    assert travelling_salesman([[0, 10, 15, 20], [10, 0, 35, 25],
                               [15, 35, 0, 30], [20, 25, 30, 0]]) == 80
    assert travelling_salesman([[0, 1, 9], [9, 0, 2], [3, 9, 0]]) == 6
    inf = float('inf')
    assert travelling_salesman([[0, 2], [inf, 0]]) == inf
    assert travelling_salesman([[0, 2], [3, 0]]) == 5
    assert travelling_salesman([[0]]) == 0
    assert travelling_salesman([]) == 0
    print("All tests passed")
