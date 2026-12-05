"""Problem: Floyd-Warshall

Given a square adjacency matrix, return all-pairs shortest distances without
modifying the input. Use float('inf') for missing edges and 0 on the diagonal.
Negative edges are allowed. Return None if any negative-weight cycle exists.

Example: [[0, 2, 9], [inf, 0, 3], [inf, inf, 0]]
      -> [[0, 2, 5], [inf, 0, 3], [inf, inf, 0]].
Expected complexity: O(V^3) time, O(V^2) auxiliary space.
"""


def floyd_warshall(graph):
    # TODO: copy the matrix; use k as the outer loop for intermediate vertices.
    # After relaxation, check the diagonal for negative cycles.
    pass


if __name__ == "__main__":
    inf = float('inf')
    graph = [[0, 5, inf, 10], [inf, 0, 3, inf],
             [inf, inf, 0, 1], [inf, inf, inf, 0]]
    original = [row[:] for row in graph]
    assert floyd_warshall(graph) == [
        [0, 5, 8, 9], [inf, 0, 3, 4], [inf, inf, 0, 1], [inf, inf, inf, 0]]
    assert graph == original
    assert floyd_warshall([[0, -2, inf], [inf, 0, 3], [inf, inf, 0]]) == [
        [0, -2, 1], [inf, 0, 3], [inf, inf, 0]]
    assert floyd_warshall([[0, -1], [-1, 0]]) is None
    assert floyd_warshall([[0, inf, inf], [inf, 0, -2], [inf, 1, 0]]) is None
    assert floyd_warshall([]) == []
    print("All tests passed")
