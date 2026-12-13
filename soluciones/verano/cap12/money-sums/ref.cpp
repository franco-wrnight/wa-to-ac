// CSES 1745 — Money Sums (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    bitset<100001> b;
    b[0] = 1;
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        b |= b << x;
    }
    vector<int> s;
    for (int v = 1; v <= 100000; v++)
        if (b[v]) s.push_back(v);
    cout << s.size() << '\n';
    for (size_t i = 0; i < s.size(); i++) cout << s[i] << " \n"[i + 1 == s.size()];
}
