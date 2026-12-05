// Aarnav Nim; 25/CS/006

#include <algorithm>
#include <iostream>
using namespace std;

int heap[100], heapSize = 0;

void insert(int value) {
    if (heapSize == 100) return;
    int i = heapSize++;
    heap[i] = value;
    while (i > 0 && heap[i] < heap[(i - 1) / 2]) {
        swap(heap[i], heap[(i - 1) / 2]);
        i = (i - 1) / 2;
    }
}

int getMin() {
    if (heapSize == 0) return -1;
    return heap[0];
}

int extractMin() {
    if (heapSize == 0) return -1;
    int result = heap[0];
    heap[0] = heap[--heapSize];
    int i = 0;
    while (2 * i + 1 < heapSize) {
        int child = 2 * i + 1;
        if (child + 1 < heapSize && heap[child + 1] < heap[child]) child++;
        if (heap[i] <= heap[child]) break;
        swap(heap[i], heap[child]);
        i = child;
    }
    return result;
}

int main() {
    int n, value;
    cout << "Enter number of elements (1-100): ";
    if (!(cin >> n) || n < 1 || n > 100) return 1;
    cout << "Enter elements: ";
    for (int i = 0; i < n; i++) {
        if (!(cin >> value)) return 1;
        insert(value);
    }
    cout << "Heap: ";
    for (int i = 0; i < heapSize; i++) cout << heap[i] << ' ';
    cout << "\nMinimum: " << getMin() << "\nExtracted order: ";
    while (heapSize > 0) cout << extractMin() << ' ';
    cout << '\n';
    return 0;
}
