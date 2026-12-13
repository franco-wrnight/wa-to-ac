// CSES 1147 — Maximum Building I (referencia)
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<int> h(m, 0);  // h[j] = celdas libres seguidas hacia arriba desde la fila actual
    ll ans = 0;
    for (int i = 0; i < n; i++) {
        string row;
        cin >> row;
        for (int j = 0; j < m; j++) h[j] = row[j] == '.' ? h[j] + 1 : 0;
        // mayor rectángulo del histograma: para cada barra, cuánto se extiende a cada lado
        vector<int> izq(m), der(m), st;
        for (int j = 0; j < m; j++) {
            while (!st.empty() && h[st.back()] >= h[j]) st.pop_back();
            izq[j] = st.empty() ? -1 : st.back();
            st.push_back(j);
        }
        st.clear();
        for (int j = m - 1; j >= 0; j--) {
            while (!st.empty() && h[st.back()] >= h[j]) st.pop_back();
            der[j] = st.empty() ? m : st.back();
            st.push_back(j);
        }
        for (int j = 0; j < m; j++) ans = max(ans, (ll)h[j] * (der[j] - izq[j] - 1));
    }
    cout << ans << '\n';
}
