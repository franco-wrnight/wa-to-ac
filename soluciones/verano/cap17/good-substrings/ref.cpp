// Codeforces 271D — Good Substrings (referencia: trie de todos los sufijos buenos, sin hashing)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string s, good;
    int k;
    cin >> s >> good >> k;
    int n = s.size();
    vector<array<int, 26>> nxt;
    nxt.reserve((size_t)n * (n + 1) / 2 + 1);
    nxt.push_back({});
    nxt[0].fill(0);
    ll distintos = 0;
    for (int i = 0; i < n; i++) {
        int u = 0, malas = 0;
        for (int j = i; j < n; j++) {
            int c = s[j] - 'a';
            malas += good[c] == '0';
            if (malas > k) break;
            if (!nxt[u][c]) {
                nxt[u][c] = nxt.size();
                nxt.push_back({});
                nxt.back().fill(0);
                distintos++;  // cada nodo nuevo es un substring bueno nuevo
            }
            u = nxt[u][c];
        }
    }
    cout << distintos << '\n';
}
