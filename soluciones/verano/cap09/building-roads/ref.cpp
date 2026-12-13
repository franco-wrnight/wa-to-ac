// CSES 1666 — Building Roads (referencia)
#include <bits/stdc++.h>
using namespace std;

vector<int> p;
int find(int x) {
    while (p[x] != x) x = p[x] = p[p[x]];
    return x;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    p.resize(n + 1);
    iota(p.begin(), p.end(), 0);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        p[find(a)] = find(b);
    }
    vector<int> reps;
    for (int v = 1; v <= n; v++)
        if (find(v) == v) reps.push_back(v);
    cout << reps.size() - 1 << '\n';
    for (size_t i = 1; i < reps.size(); i++) cout << reps[i - 1] << ' ' << reps[i] << '\n';
}
