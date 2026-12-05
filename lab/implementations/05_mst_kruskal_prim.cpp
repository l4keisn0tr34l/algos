// Aarnav Nim; 25/CS/006

#include <algorithm>
#include <climits>
#include <iostream>
using namespace std;

struct Edge { int u, v, w; };
int parent[10];

int find(int x) {
    if (parent[x] == x) return x;
    return parent[x] = find(parent[x]);
}

bool compare(Edge a, Edge b) { return a.w < b.w; }

void kruskal(int n, Edge edges[], int e) {
    for (int i = 0; i < n; i++) parent[i] = i;
    sort(edges, edges + e, compare);
    int total = 0, selected = 0;
    cout << "Kruskal MST:\n";
    for (int i = 0; i < e; i++) {
        int a = find(edges[i].u), b = find(edges[i].v);
        if (a != b) {
            parent[a] = b;
            selected++;
            total += edges[i].w;
            cout << edges[i].u << " - " << edges[i].v;
            cout << " : " << edges[i].w << '\n';
        }
    }
    if (selected != n - 1) cout << "Graph is disconnected; no MST.\n";
    else cout << "Total: " << total << '\n';
}

void prim(int n, int graph[10][10]) {
    int key[10], from[10];
    bool used[10] = {};
    for (int i = 0; i < n; i++) { key[i] = INT_MAX; from[i] = -1; }
    key[0] = 0;
    int total = 0;
    cout << "\nPrim MST:\n";
    for (int count = 0; count < n; count++) {
        int u = -1;
        for (int v = 0; v < n; v++)
            if (!used[v] && (u == -1 || key[v] < key[u])) u = v;
        if (key[u] == INT_MAX) {
            cout << "Graph is disconnected; no MST.\n";
            return;
        }
        used[u] = true;
        total += key[u];
        if (from[u] != -1)
            cout << from[u] << " - " << u << " : " << key[u] << '\n';
        for (int v = 0; v < n; v++) {
            if (graph[u][v] > 0 && !used[v] && graph[u][v] < key[v]) {
                key[v] = graph[u][v];
                from[v] = u;
            }
        }
    }
    cout << "Total: " << total << '\n';
}

int main() {
    int n = 4, e = 5;
    Edge edges[5] = {{0,1,10}, {0,2,6}, {0,3,5}, {1,3,15}, {2,3,4}};
    int graph[10][10] = {};
    for (int i = 0; i < e; i++) {
        int u = edges[i].u, v = edges[i].v;
        graph[u][v] = graph[v][u] = edges[i].w;
    }
    kruskal(n, edges, e);
    prim(n, graph);
    return 0;
}
