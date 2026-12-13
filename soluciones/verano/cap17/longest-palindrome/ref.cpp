// CSES 1111 — Longest Palindrome (referencia, Manacher)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string s;
    cin >> s;
    // t = #s0#s1#...#: d[i] = radio del palíndromo máximo centrado en i (en t)
    string t = "#";
    for (char ch : s) t += ch, t += '#';
    int m = t.size();
    vector<int> d(m, 0);
    for (int i = 0, l = 0, r = -1; i < m; i++) {
        int k = (i > r) ? 1 : min(d[l + r - i], r - i + 1);
        while (i - k >= 0 && i + k < m && t[i - k] == t[i + k]) k++;
        d[i] = k--;
        if (i + k > r) l = i - k, r = i + k;
    }
    int best = 0, pos = 0;
    for (int i = 0; i < m; i++) {
        int len = d[i] - 1;  // largo en s
        if (len > best) best = len, pos = (i - len) / 2;
    }
    cout << s.substr(pos, best) << '\n';
}
