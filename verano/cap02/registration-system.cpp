// https://codeforces.com/problemset/problem/4/C
#include <bits/stdc++.h>
using namespace std;

#if defined(LOCAL) && __has_include("debug.h")  // CPH y Code Runner no pasan -I lib: ahí dbg no imprime
#include "debug.h"
#else
#define dbg(...)
#endif
#define MAXLEN 34

using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    ll cases = 0;
    vector<string> names;
    cin >> cases;
    for(ll i = 0; i < cases; i++){
        string name;
        cin >> name;
        names.push_back(name);
    }

    map<string, ll> name_count;

    for(ll i = 0; i < cases; i++){
        string name = names[i];
        ll count = 0;

        count = name_count[name];
        name_count[name] = count + 1;

        if(count == 0){
            cout << "OK" << endl;
        } else {
            cout << name << count << endl;
        }
    }
}
