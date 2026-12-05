// Aarnav Nim; 25/CS/006

#include <climits>
#include <iostream>
using namespace std;

int main() {
    int n, graph[10][10], source;
    long long dist[10], INF = LLONG_MAX / 4;
    bool used[10] = {};
    cout << "Enter number of vertices (1-10): ";
    if (!(cin >> n) || n < 1 || n > 10) return 1;
    cout << "Enter adjacency matrix (0 means no edge):\n";
    for (int i = 0; i < n; i++) {
        dist[i] = INF;
        for (int j = 0; j < n; j++) {
            if (!(cin >> graph[i][j]) || graph[i][j] < 0) {
                cout << "Weights must be non-negative.\n";
                return 1;
            }
        }
    }
    cout << "Enter source vertex (0-based): ";
    if (!(cin >> source) || source < 0 || source >= n) return 1;
    dist[source] = 0;
    for (int count = 0; count < n; count++) {
        int u = -1;
        for (int v = 0; v < n; v++)
            if (!used[v] && (u == -1 || dist[v] < dist[u])) u = v;
        if (dist[u] == INF) break;
        used[u] = true;
        for (int v = 0; v < n; v++) {
            if (graph[u][v] > 0 && !used[v] &&
                dist[u] + graph[u][v] < dist[v])
                dist[v] = dist[u] + graph[u][v];
        }
    }
    cout << "Vertex  Distance\n";
    for (int i = 0; i < n; i++) {
        cout << i << "       ";
        if (dist[i] == INF) cout << "Unreachable\n";
        else cout << dist[i] << '\n';
    }
    return 0;
}
