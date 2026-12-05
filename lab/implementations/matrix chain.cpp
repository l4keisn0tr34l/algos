// Aarnav Nim; 25/CS/006

#include <climits>
#include <iomanip>
#include <iostream>
using namespace std;

int main() {
    int n, p[21];
    cout << "Enter number of matrices (1-20): ";
    if (!(cin >> n) || n < 1 || n > 20) return 1;
    cout << "Enter dimensions array (1-10000):\n";
    for (int i = 0; i <= n; i++) {
        if (!(cin >> p[i]) || p[i] < 1 || p[i] > 10000) return 1;
    }
    long long M[21][21] = {};
    for (int length = 2; length <= n; length++) {
        for (int i = 1; i <= n - length + 1; i++) {
            int j = i + length - 1;
            M[i][j] = LLONG_MAX;
            for (int k = i; k < j; k++) {
                long long cost = M[i][k] + M[k + 1][j]
                               + 1LL * p[i - 1] * p[k] * p[j];
                if (cost < M[i][j]) M[i][j] = cost;
            }
        }
    }
    cout << "\nDP Cost Table:\n";
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) cout << setw(8) << M[i][j] << ' ';
        cout << '\n';
    }
    cout << "\nMinimum Multiplications: " << M[1][n] << '\n';
    return 0;
}
