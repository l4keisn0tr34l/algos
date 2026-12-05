// Aarnav Nim; 25/CS/006

#include <algorithm>
#include <iostream>
using namespace std;

int heap[20], heapSize = 0, weight[20];

void insert(int node) {
    int i = heapSize++;
    heap[i] = node;
    while (i > 0 && weight[heap[i]] < weight[heap[(i - 1) / 2]]) {
        swap(heap[i], heap[(i - 1) / 2]);
        i = (i - 1) / 2;
    }
}

int extractMin() {
    int node = heap[0];
    heap[0] = heap[--heapSize];
    int i = 0;
    while (2 * i + 1 < heapSize) {
        int child = 2 * i + 1;
        if (child + 1 < heapSize &&
            weight[heap[child + 1]] < weight[heap[child]]) child++;
        if (weight[heap[i]] <= weight[heap[child]]) break;
        swap(heap[i], heap[child]);
        i = child;
    }
    return node;
}

int main() {
    int n = 6;
    char ch[10] = {'a', 'b', 'c', 'd', 'e', 'f'};
    int freq[10] = {5, 9, 12, 13, 16, 45};
    int parent[20], left[20], total = 2 * n - 1;
    for (int i = 0; i < total; i++) parent[i] = left[i] = -1;
    for (int i = 0; i < n; i++) {
        weight[i] = freq[i];
        insert(i);
    }
    for (int i = n; i < total; i++) {
        int a = extractMin(), b = extractMin();
        weight[i] = weight[a] + weight[b];
        parent[a] = parent[b] = i;
        left[i] = a;
        insert(i);
    }
    int totalBits = 0, totalFrequency = 0;
    cout << "Codes:\n";
    for (int i = 0; i < n; i++) {
        char code[20];
        int length = 0, child = i;
        while (parent[child] != -1) {
            int p = parent[child];
            code[length++] = left[p] == child ? '0' : '1';
            child = p;
        }
        if (length == 0) code[length++] = '0';
        cout << ch[i] << ": ";
        for (int j = length - 1; j >= 0; j--) cout << code[j];
        cout << '\n';
        totalBits += freq[i] * length;
        totalFrequency += freq[i];
    }
    cout << "Average length: " << (double)totalBits / totalFrequency << '\n';
    return 0;
}
