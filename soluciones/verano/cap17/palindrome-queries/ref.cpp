// CSES 2420 — Palindrome Queries (referencia: Fenwick de hashes mod 2^61-1, al derecho y al revés)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
using ull = unsigned long long;
const ull MOD = (1ULL << 61) - 1, B = 1000003921ULL;

ull mul(ull a, ull b) {
    __uint128_t c = (__uint128_t)a * b;
    ull r = (ull)(c & MOD) + (ull)(c >> 61);
    return r >= MOD ? r - MOD : r;
}
ull add(ull a, ull b) { return (a + b) % MOD; }
ull sub(ull a, ull b) { return (a + MOD - b) % MOD; }

struct Fenwick {
    int n;
    vector<ull> t;
    Fenwick(int n) : n(n), t(n + 1, 0) {}
    void upd(int i, ull v) { for (i++; i <= n; i += i & -i) t[i] = add(t[i], v); }
    ull pre(int i) { ull s = 0; for (; i > 0; i -= i & -i) s = add(s, t[i]); return s; }  // [0, i)
    ull range(int l, int r) { return sub(pre(r + 1), pre(l)); }                          // [l, r]
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    string s;
    cin >> n >> m >> s;
    vector<ull> pw(n + 1, 1);
    for (int i = 1; i <= n; i++) pw[i] = mul(pw[i - 1], B);
    Fenwick fw(n), bw(n);  // fw: s[i]·B^i ; bw: s[i]·B^(n-1-i)
    for (int i = 0; i < n; i++) {
        fw.upd(i, mul(s[i] - 'a' + 1, pw[i]));
        bw.upd(i, mul(s[i] - 'a' + 1, pw[n - 1 - i]));
    }
    string out;
    while (m--) {
        int t;
        cin >> t;
        if (t == 1) {
            int k;
            char x;
            cin >> k >> x;
            k--;
            fw.upd(k, sub(mul(x - 'a' + 1, pw[k]), mul(s[k] - 'a' + 1, pw[k])));
            bw.upd(k, sub(mul(x - 'a' + 1, pw[n - 1 - k]), mul(s[k] - 'a' + 1, pw[n - 1 - k])));
            s[k] = x;
        } else {
            int a, b;
            cin >> a >> b;
            a--, b--;
            // fw(a..b)·B^(n-1-b) y bw(a..b)·B^a quedan con la misma escala
            ull f = mul(fw.range(a, b), pw[n - 1 - b]), g = mul(bw.range(a, b), pw[a]);
            out += f == g ? "YES\n" : "NO\n";
        }
    }
    cout << out;
}
