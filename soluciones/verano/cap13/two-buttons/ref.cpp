// Codeforces 520B — Two Buttons (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    // al revés desde m: si es impar, la última operación fue -1 (deshacer: +1); si es par y
    // mayor que n, conviene deshacer un ×2 (dividir); cuando m ≤ n, solo quedan los +1
    int ops = 0;
    while (m > n) {
        if (m % 2) m++;
        else m /= 2;
        ops++;
    }
    cout << ops + (n - m) << '\n';
}
