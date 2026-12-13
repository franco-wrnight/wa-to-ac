// Codeforces 25D — Roads not only in Berland (referencia)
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
    int n;
    cin >> n;
    p.resize(n + 1);
    iota(p.begin(), p.end(), 0);
    vector<pair<int, int>> sobran;
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        cin >> a >> b;
        int ra = find(a), rb = find(b);
        if (ra == rb) sobran.push_back({a, b});
        else p[ra] = rb;
    }
    vector<int> reps;
    for (int v = 1; v <= n; v++)
        if (find(v) == v) reps.push_back(v);
    cout << sobran.size() << '\n';
    for (size_t i = 0; i < sobran.size(); i++)
        cout << sobran[i].first << ' ' << sobran[i].second << ' ' << reps[i] << ' ' << reps[i + 1] << '\n';
}
