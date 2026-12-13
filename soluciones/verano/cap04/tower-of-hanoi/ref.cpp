// CSES 2165 — Tower of Hanoi (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<pair<int, int>> mov;

void hanoi(int n, int a, int c, int b) {  // mueve n discos de a a c usando b
    if (n == 0) return;
    hanoi(n - 1, a, b, c);
    mov.push_back({a, c});
    hanoi(n - 1, b, c, a);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    hanoi(n, 1, 3, 2);
    cout << mov.size() << '\n';
    for (auto [a, b] : mov) cout << a << ' ' << b << '\n';
}
