// Codeforces 1167C — News Distribution (referencia)
#include <bits/stdc++.h>
using namespace std;

vector<int> p, sz;
int find(int x) {
    while (p[x] != x) x = p[x] = p[p[x]];
    return x;
}
void unir(int a, int b) {
    a = find(a), b = find(b);
    if (a == b) return;
    if (sz[a] < sz[b]) swap(a, b);
    p[b] = a;
    sz[a] += sz[b];
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    p.resize(n + 1);
    iota(p.begin(), p.end(), 0);
    sz.assign(n + 1, 1);
    for (int i = 0; i < m; i++) {
        int k;
        cin >> k;
        int primero = -1;
        for (int j = 0; j < k; j++) {
            int x;
            cin >> x;
            if (primero == -1) primero = x;
            else unir(primero, x);
        }
    }
    for (int v = 1; v <= n; v++) cout << sz[find(v)] << " \n"[v == n];
}
