"""Reference solution: Floyd-Warshall

Given a square adjacency matrix, return all-pairs shortest distances without
modifying the input. Use float('inf') for missing edges and 0 on the diagonal.
Negative edges are allowed. Return None if any negative-weight cycle exists.
Time: O(V^3). Auxiliary space: O(V^2).
"""


def floyd_warshall(graph):
    n = len(graph)
    dist = [row[:] for row in graph]
    # A zero-length path is always available, but preserve negative self-loops.
    for i in range(n):
        dist[i][i] = min(0, dist[i][i])
    for k in range(n):
        for i in range(n):
            for j in range(n):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    if any(dist[i][i] < 0 for i in range(n)):
        return None
    return dist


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
