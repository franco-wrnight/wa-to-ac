// CSES 2220 — Counting Numbers (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

string s;
ll memo[20][11][2][2];
bool vis[20][11][2][2];

// pos: dígito actual; ult: último dígito puesto (10 = ninguno); menor: ya soy < s; emp: ya empecé
ll f(int pos, int ult, int menor, int emp) {
    if (pos == (int)s.size()) return 1;
    ll& r = memo[pos][ult][menor][emp];
    if (vis[pos][ult][menor][emp]) return r;
    vis[pos][ult][menor][emp] = true;
    r = 0;
    int tope = menor ? 9 : s[pos] - '0';
    for (int d = 0; d <= tope; d++) {
        if (emp && d == ult) continue;
        int nemp = emp || d != 0;
        r += f(pos + 1, nemp ? d : 10, menor || d < tope, nemp);
    }
    return r;
}

ll cuenta(ll x) {  // cuántos en [0, x] no tienen dígitos vecinos iguales
    if (x < 0) return 0;
    s = to_string(x);
    memset(vis, 0, sizeof vis);
    return f(0, 10, 0, 0);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    ll a, b;
    cin >> a >> b;
    cout << cuenta(b) - cuenta(a - 1) << '\n';
}
