// Aarnav Nim; 25/CS/006

#include <algorithm>
#include <iostream>
using namespace std;

struct Item {
    double v, w;
};

bool cmp(Item x, Item y) {
    return x.v / x.w > y.v / y.w;
}

int main() {
    Item a[100];
    int n;
    double cap, ans = 0;
    cout << "Enter number of items (1-100): ";
    if (!(cin >> n) || n < 1 || n > 100) {
        cout << "Invalid item count.\n";
        return 1;
    }
    cout << "Enter value and weight for each item:\n";
    for (int i = 0; i < n; i++) {
        if (!(cin >> a[i].v >> a[i].w) || a[i].v < 0 || a[i].w <= 0) {
            cout << "Values must be non-negative and weights positive.\n";
            return 1;
        }
    }
    cout << "Enter capacity: ";
    if (!(cin >> cap) || cap < 0) {
        cout << "Invalid capacity.\n";
        return 1;
    }
    sort(a, a + n, cmp);
    for (int i = 0; i < n && cap > 0; i++) {
        double take = min(cap, a[i].w);
        ans += take * a[i].v / a[i].w;
        cap -= take;
    }
    cout << "Maximum profit: " << ans << '\n';
    return 0;
}
