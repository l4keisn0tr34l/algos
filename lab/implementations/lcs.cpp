// Aarnav Nim; 25/CS/006

#include <algorithm>
#include <iomanip>
#include <iostream>
#include <string>
using namespace std;

int main() {
    string a, b;
    cout << "Enter first string: ";
    cin >> a;
    cout << "Enter second string: ";
    cin >> b;
    if (!cin || a.length() > 100 || b.length() > 100) {
        cout << "Enter strings of at most 100 characters.\n";
        return 1;
    }
    int m = a.length(), n = b.length();
    int C[101][101] = {};
    char direction[101][101];
    for (int i = 0; i <= m; i++)
        for (int j = 0; j <= n; j++) direction[i][j] = '-';

    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            if (a[i - 1] == b[j - 1]) {
                C[i][j] = 1 + C[i - 1][j - 1];
                direction[i][j] = 'D';
            } else if (C[i - 1][j] >= C[i][j - 1]) {
                C[i][j] = C[i - 1][j];
                direction[i][j] = 'U';
            } else {
                C[i][j] = C[i][j - 1];
                direction[i][j] = 'L';
            }
        }
    }
    cout << "\nLCS Length Table:\n";
    for (int i = 0; i <= m; i++) {
        for (int j = 0; j <= n; j++) cout << setw(3) << C[i][j] << ' ';
        cout << '\n';
    }
    cout << "\nDirection Table (D: diagonal, U: up, L: left):\n";
    for (int i = 0; i <= m; i++) {
        for (int j = 0; j <= n; j++) cout << setw(3) << direction[i][j] << ' ';
        cout << '\n';
    }
    string lcs;
    int i = m, j = n;
    while (i > 0 && j > 0) {
        if (direction[i][j] == 'D') {
            lcs = a[i - 1] + lcs;
            i--; j--;
        } else if (direction[i][j] == 'U') i--;
        else j--;
    }
    cout << "\nLCS: " << lcs << "\nLength: " << C[m][n] << '\n';
    return 0;
}
