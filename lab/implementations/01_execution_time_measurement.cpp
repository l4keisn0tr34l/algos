// Aarnav Nim; 25/CS/006

#include <chrono>
#include <iomanip>
#include <iostream>
using namespace std;

long long sample_algorithm(int n) {
    long long total = 0;
    for (int i = 0; i < n; i++) total += i;
    return total;
}

int main() {
    int sizes[3] = {10000, 100000, 1000000};
    cout << fixed << setprecision(9);
    for (int n : sizes) {
        auto start = chrono::steady_clock::now();
        long long result = sample_algorithm(n);
        auto end = chrono::steady_clock::now();
        chrono::duration<double> elapsed = end - start;
        cout << "N: " << n << "\nResult: " << result << '\n';
        cout << "Execution time: " << elapsed.count() << " seconds\n\n";
    }
    return 0;
}
