"""Reference solution: Travelling Salesman (Bitmask DP)

Given a square cost matrix, start at city 0, visit every other city exactly
once, and return to 0. Return the minimum tour cost, or float('inf') if no
tour exists. Missing edges use float('inf'); directed costs are allowed.
For zero or one city return 0.
Time: O(n^2 * 2^n). Auxiliary space: O(n * 2^n).
"""

from functools import lru_cache


def travelling_salesman(cost):
    n = len(cost)
    if n <= 1:
        return 0
    all_visited = (1 << n) - 1

    @lru_cache(None)
    def visit(mask, city):
        if mask == all_visited:
            return cost[city][0]
        best = float('inf')
        for nxt in range(n):
            if not (mask & (1 << nxt)) and cost[city][nxt] != float('inf'):
                best = min(best, cost[city][nxt] + visit(mask | (1 << nxt), nxt))
        return best

    return visit(1, 0)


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
