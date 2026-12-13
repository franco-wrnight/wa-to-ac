// Codeforces 166E — Tetrahedron (referencia: DP de dos estados, en D / en otro vértice)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const ll MOD = 1e9 + 7;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    ll enD = 1, fuera = 0;  // caminos de largo i que terminan en D / en uno de A, B, C (en total)
    for (int i = 0; i < n; i++) {
        ll nD = fuera % MOD;                    // desde cualquiera de A, B, C hay 1 arista a D
        ll nF = (3 * enD + 2 * fuera) % MOD;    // desde D hay 3; desde A/B/C, 2 a los otros dos
        enD = nD, fuera = nF;
    }
    cout << enD << '\n';
}
