// Codeforces 4C — Registration System (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    unordered_map<string, int> cnt;
    cnt.reserve(2 * n);
    string s;
    for (int i = 0; i < n; i++) {
        cin >> s;
        int &c = cnt[s];
        if (c == 0) cout << "OK\n";
        else cout << s << c << '\n';
        c++;
    }
}
