// Aarnav Nim; 25/CS/006

#include <algorithm>
#include <iostream>
using namespace std;

void merge(int a[], int left, int mid, int right) {
    int temp[100], i = left, j = mid + 1, k = left;
    while (i <= mid && j <= right) {
        if (a[i] <= a[j]) temp[k++] = a[i++];
        else temp[k++] = a[j++];
    }
    while (i <= mid) temp[k++] = a[i++];
    while (j <= right) temp[k++] = a[j++];
    for (i = left; i <= right; i++) a[i] = temp[i];
}

void mergeSort(int a[], int n) {
    for (int size = 1; size < n; size *= 2) {
        for (int left = 0; left < n - size; left += 2 * size) {
            int mid = left + size - 1;
            int right = min(left + 2 * size - 1, n - 1);
            merge(a, left, mid, right);
        }
    }
}

int main() {
    int n, a[100];
    cout << "Enter number of elements (1-100): ";
    if (!(cin >> n) || n < 1 || n > 100) return 1;
    cout << "Enter elements: ";
    for (int i = 0; i < n; i++) cin >> a[i];
    if (!cin) return 1;
    mergeSort(a, n);
    cout << "Sorted array: ";
    for (int i = 0; i < n; i++) cout << a[i] << ' ';
    cout << '\n';
    return 0;
}
