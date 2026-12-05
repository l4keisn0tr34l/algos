// Aarnav Nim; 25/CS/006

#include <iomanip>
#include <iostream>
using namespace std;

int main() {
    int n, W, wt[21], val[21];
    cout << "Enter number of items (1-20): ";
    if (!(cin >> n) || n < 1 || n > 20) {
        cout << "Invalid item count.\n";
        return 1;
    }
    cout << "Enter weights and profits:\n";
    for (int i = 1; i <= n; i++) {
        if (!(cin >> wt[i] >> val[i]) || wt[i] <= 0 || val[i] < 0) {
            cout << "Weights must be positive and profits non-negative.\n";
            return 1;
        }
    }
    cout << "Enter capacity (0-100): ";
    if (!(cin >> W) || W < 0 || W > 100) {
        cout << "Invalid capacity.\n";
        return 1;
    }

    long long C[21][101] = {};
    int Keep[21][101] = {};
    for (int i = 1; i <= n; i++) {
        for (int w = 0; w <= W; w++) {
            C[i][w] = C[i - 1][w];
            if (wt[i] <= w && val[i] + C[i - 1][w - wt[i]] > C[i][w]) {
                C[i][w] = val[i] + C[i - 1][w - wt[i]];
                Keep[i][w] = 1;
            }
        }
    }
    cout << "\nC[][] Table:\n";
    for (int i = 0; i <= n; i++) {
        for (int w = 0; w <= W; w++) cout << setw(4) << C[i][w] << ' ';
        cout << '\n';
    }
    cout << "\nKeep[][] Table:\n";
    for (int i = 0; i <= n; i++) {
        for (int w = 0; w <= W; w++) cout << setw(4) << Keep[i][w] << ' ';
        cout << '\n';
    }
    cout << "\nMaximum Profit: " << C[n][W] << "\nSelected Items: ";
    int w = W;
    for (int i = n; i >= 1; i--) {
        if (Keep[i][w]) {
            cout << i << ' ';
            w -= wt[i];
        }
    }
    cout << '\n';
    return 0;
}
