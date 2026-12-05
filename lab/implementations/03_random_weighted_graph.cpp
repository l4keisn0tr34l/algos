// Aarnav Nim; 25/CS/006

#include <cstdlib>
#include <ctime>
#include <iostream>
using namespace std;

int main() {
    int n, density;
    int graph[20][20] = {}, adj[20][20], cost[20][20], degree[20] = {};
    cout << "Enter vertices (1-20) and density percentage (0-100): ";
    if (!(cin >> n >> density) || n < 1 || n > 20 ||
        density < 0 || density > 100) return 1;
    int edges = density * n * (n - 1) / 200;
    int count = 0;
    srand(time(0));
    while (count < edges) {
        int u = rand() % n, v = rand() % n;
        if (u != v && graph[u][v] == 0) {
            int w = rand() % edges + 1;
            graph[u][v] = graph[v][u] = w;
            adj[u][degree[u]] = v;
            cost[u][degree[u]++] = w;
            adj[v][degree[v]] = u;
            cost[v][degree[v]++] = w;
            count++;
        }
    }
    cout << "Number of edges: " << edges << "\nAdjacency Matrix:\n";
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) cout << graph[i][j] << ' ';
        cout << '\n';
    }
    cout << "Adjacency List (vertex, weight):\n";
    for (int i = 0; i < n; i++) {
        cout << i << ": ";
        for (int j = 0; j < degree[i]; j++)
            cout << '(' << adj[i][j] << ',' << cost[i][j] << ") ";
        cout << '\n';
    }
    return 0;
}
