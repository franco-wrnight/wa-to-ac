// debug.h — solo se incluye localmente (el template lo protege con #ifdef LOCAL).
// dbg(x, y, v) imprime a stderr:  [L12] x = 3 | y = 4 | v = {1, 2, 3}
// En CSES LOCAL no está definido, así que dbg(...) desaparece.
#pragma once
#include <bits/stdc++.h>
#include <unistd.h>

namespace dbg_ns {
using namespace std;

template <class T> void p(const T& x);

inline void p(const string& s) { cerr << '"' << s << '"'; }
inline void p(const char* s) { cerr << '"' << s << '"'; }
inline void p(char c) { cerr << '\'' << c << '\''; }
inline void p(bool b) { cerr << (b ? "true" : "false"); }
template <class A, class B> void p(const pair<A, B>& x) {
    cerr << '('; p(x.first); cerr << ", "; p(x.second); cerr << ')';
}
template <class... Ts> void p(const tuple<Ts...>& t) {
    cerr << '(';
    apply([](const auto&... xs) { int i = 0; ((cerr << (i++ ? ", " : ""), p(xs)), ...); }, t);
    cerr << ')';
}
template <class T, class C> void p(priority_queue<T, vector<T>, C> q) {
    vector<T> v; while (!q.empty()) v.push_back(q.top()), q.pop(); p(v);
}
template <class T> void p(stack<T> s) {
    vector<T> v; while (!s.empty()) v.push_back(s.top()), s.pop(); reverse(v.begin(), v.end()); p(v);
}
template <class T> void p(queue<T> q) {
    vector<T> v; while (!q.empty()) v.push_back(q.front()), q.pop(); p(v);
}
template <class T> void p(const T& x) {
    if constexpr (requires { x.begin(); x.end(); }) {
        cerr << '{'; bool f = true;
        for (const auto& e : x) { if (!f) cerr << ", "; f = false; p(e); }
        cerr << '}';
    } else {
        cerr << x;
    }
}
inline void names(const char*) {}
template <class T, class... R> void out(const char* names, const T& x, const R&... rest) {
    const char* c = names; int depth = 0;
    while (*c && !(*c == ',' && depth == 0)) {
        if (strchr("([{<", *c)) depth++;
        if (strchr(")]}>", *c)) depth--;
        c++;
    }
    cerr.write(names, c - names) << " = "; p(x);
    if constexpr (sizeof...(rest) > 0) { cerr << " | "; out(c + 1 + (c[1] == ' '), rest...); }
}
}  // namespace dbg_ns

namespace dbg_ns { inline const bool color = isatty(2); }
#define dbg(...) (std::cerr << (dbg_ns::color ? "\033[33m" : "") << "[L" << __LINE__ << "] ", \
                  dbg_ns::out(#__VA_ARGS__, __VA_ARGS__), \
                  std::cerr << (dbg_ns::color ? "\033[0m" : "") << std::endl)
