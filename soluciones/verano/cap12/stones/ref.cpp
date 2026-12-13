// AtCoder EDPC K — Stones (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<int> a(n);
    for (auto& x : a) cin >> x;
    vector<char> gana(k + 1, 0);  // gana[i]: el que juega con i piedras gana
    for (int i = 1; i <= k; i++)
        for (int x : a)
            if (x <= i && !gana[i - x]) {
                gana[i] = 1;
                break;
            }
    cout << (gana[k] ? "First" : "Second") << '\n';
}
