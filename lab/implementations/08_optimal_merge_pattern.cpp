// Aarnav Nim; 25/CS/006

#include <functional>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

int main() {
    int n;
    cout << "Enter number of files (1-100): ";
    if (!(cin >> n) || n < 1 || n > 100) {
        cout << "Invalid file count.\n";
        return 1;
    }
    priority_queue<long long, vector<long long>, greater<long long>> heap;
    cout << "Enter file sizes (1-1000000000): ";
    for (int i = 0; i < n; i++) {
        long long size;
        if (!(cin >> size) || size < 1 || size > 1000000000) {
            cout << "Invalid file size.\n";
            return 1;
        }
        heap.push(size);
    }
    long long total = 0;
    cout << "Merge steps:\n";
    while (heap.size() > 1) {
        long long a = heap.top(); heap.pop();
        long long b = heap.top(); heap.pop();
        long long cost = a + b;
        cout << a << " + " << b << " = " << cost << '\n';
        total += cost;
        heap.push(cost);
    }
    cout << "Minimum total cost: " << total << '\n';
    return 0;
}
