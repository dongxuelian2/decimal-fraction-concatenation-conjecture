// F5 test for pure equal-prefix A1. All polynomial coefficient lists start low.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <sstream>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using row = vector<int>;
using matrix = vector<row>;
bool direct = false;
void check(bool valid) {
    if (!valid) {
        cerr << "Invalid test data or control failure.\n";
        exit(1);
    }
}
int get(const row &f, int i) {
    return i >= 0 && i < int(f.size()) ? f[i] : 0;
}
int mul_at(const row &f, const row &g, int i) {
    int v = 0;
    for (int j = max(0, i + 1 - int(g.size())); j <= i && j < int(f.size()); ++j)
        v += f[j] * g[i - j];
    return v % 5;
}
void put(row &f, int i, int v) {
    if (i >= 0 && i < int(f.size()))
        f[i] = (f[i] + v) % 5;
}
string show(const row &a) {
    string s;
    for (int v : a)
        s += char('0' + v);
    return s;
}
int inv(int v) {
    return v * v * v % 5;
}
uint64_t systems = 0, nonempty = 0, points = 0, hits = 0;
int maximum = 0;
bool is_square(row f) {
    while (!f.empty() && !f.back())
        f.pop_back();
    if (f.empty())
        return true;
    if (f.size() % 2 == 0 || (f.back() != 1 && f.back() != 4))
        return false;
    reverse(f.begin(), f.end());
    row root((f.size() + 1) / 2);
    root[0] = f[0] == 1 ? 1 : 2;
    for (int i = 1; i < int(root.size()); ++i)
        root[i] = ((5 + f[i] - mul_at(root, root, i)) * inv(2 * root[0])) % 5;
    for (int i = int(root.size()); i < int(f.size()); ++i)
        if (mul_at(root, root, i) != f[i])
            return false;
    return true;
}
uint64_t rank2 = 0, rank1 = 0, filters = 0;
struct conic {
    int d, l, p, c;
    row J, H, F, T, R, S, U, W;
    conic(int d_, int l_, int p_, int c_, const row &j, const row &h)
        : d(d_), l(l_), p(p_), c(c_), J(j), H(h) {
        check(int(J.size()) == l - d + 1 && int(H.size()) == 2 * d - l + 1);
        for (int i = 0; i <= d; ++i)
            check(mul_at(J, H, i) == int(i == 0 || i == d));
        check(J.back() == 1 && J.front() == 1);
        // Power series at infinity. R^2 = 1 - F^2 and RS = 1 - FT.
        int n = 6 * l + 3 * p + 10;
        T = row(n);
        put(T, p, 1);
        put(T, p + d, 1);
        F = T;
        for (int i = 0; i < int(J.size()); ++i)
            put(F, p + d + l - i, c * J[i]);
        R = row(n);
        S = row(n);
        R[0] = S[0] = 1;
        U = W = S;
        for (int i = 1; i < n; ++i) {
            R[i] = 2 * (mul_at(F, F, i) + mul_at(R, R, i)) % 5;
            S[i] = 4 * (mul_at(F, T, i) + mul_at(R, S, i)) % 5;
            // U = R / reversed J and W = S / reversed J.
            int u = R[i], w = S[i];
            for (int k = 1; k < int(J.size()) && k <= i; ++k) {
                u += 4 * J[J.size() - 1 - k] * U[i - k];
                w += 4 * J[J.size() - 1 - k] * W[i - k];
            }
            U[i] = u % 5;
            W[i] = w % 5;
        }
    }
    // Fix ord(a)=ord(z)=0, deg(a)=A, deg(z)<=B. Symbols V=t^l a, X=J x, D=J y.
    void block(int s, int A, int B, int sign) {
        ++systems;
        int iz = A + 1, iy = iz + B + 1, n = iy + (d + A - s + 1);
        matrix m;
        auto eq = [&]() -> row & {
            m.emplace_back(n);
            return m.back();
        };
        auto xterm = [&](row &r, int i, int scale) {
            int k = d + p + i;
            if (k >= 0 && k <= A)
                put(r, k, scale * c);
            for (int j = 0; j < int(H.size()); ++j) {
                if (k - l - j >= 0 && k - l - j <= A)
                    put(r, k - l - j, scale * H[j]);
                if (k - j >= 0 && k - j <= B)
                    put(r, iz + k - j, scale * H[j]);
            }
        };
        for (int i = -d - p; i < s; ++i)
            xterm(eq(), i, 1);
        for (int i = s; i < l - s; ++i) {
            auto &r = eq();
            put(r, iy + i - s, 1);
            xterm(r, i, sign);
        }
        for (int i = l + A; i > 2 * B - l - A; --i) {
            auto &r = eq();
            for (int j = 0; j <= A; ++j)
                r[j] = 4 * get(R, l + j - i) % 5;
            for (int j = 0; j <= B; ++j)
                r[iz + j] = 4 * get(S, j - i) % 5;
            for (int j = 0; j < int(J.size()); ++j)
                if (i - j >= s)
                    put(r, iy + i - j - s, J[j]);
        }
        // a(0)=1. Eliminate all other variables first.
        row piv, free_cols;
        for (int j = 1; j < n; ++j) {
            int i = piv.size(), k = i;
            while (k < int(m.size()) && !m[k][j])
                ++k;
            if (k == int(m.size())) {
                free_cols.push_back(j);
                continue;
            }
            swap(m[k], m[i]);
            piv.push_back(j);
            int v = inv(m[i][j]);
            m[i][0] = m[i][0] * v % 5;
            for (int u = j; u < n; ++u)
                m[i][u] = m[i][u] * v % 5;
            for (k = i + 1; k < int(m.size()); ++k)
                if (m[k][j]) {
                    int w = 5 - m[k][j];
                    m[k][0] = (m[k][0] + w * m[i][0]) % 5;
                    for (int u = j; u < n; ++u)
                        m[k][u] = (m[k][u] + w * m[i][u]) % 5;
                }
        }
        for (int i = int(piv.size()); i < int(m.size()); ++i)
            if (m[i][0])
                return;
        nonempty++;
        maximum = max(maximum, int(free_cols.size()));
        auto solve = [&](int j) {
            row v(n);
            v[j] = 1;
            for (int i = int(piv.size()) - 1; i >= 0; --i) {
                int w = m[i][0] * v[0];
                for (int k = piv[i] + 1; k < n; ++k)
                    w += m[i][k] * v[k];
                v[piv[i]] = 4 * w % 5;
            }
            return v;
        };
        auto quad = [&](const row &v) {
            row a(v.begin(), v.begin() + iz), z(v.begin() + iz, v.begin() + iy),
                y(v.begin() + iy, v.end());
            row x(d + A - s + 1);
            for (int i = s; i <= d + A; i++) {
                int k = d + p + i;
                x[i - s] = (c * get(a, k) + mul_at(H, a, k - l) + mul_at(H, z, k)) % 5;
            }
            row X(l + A - s + 1), D(l + A - s + 1);
            for (int i = 0; i < int(X.size()); ++i)
                X[i] = mul_at(J, x, i), D[i] = mul_at(J, y, i);
            row q(2 * (l + A - s) + 1);
            for (int i = 0; i < int(q.size()); ++i) {
                int sum = mul_at(X, X, i) + mul_at(D, D, i);
                int rhs = mul_at(a, a, i + 2 * s - 2 * l) + 2 * mul_at(a, z, i + 2 * s - l);
                q[i] = (sum + 20 - rhs) % 5;
            }
            return q;
        };
        // The determinant in Section 3 of a1-pure-residue.md bounds
        // the rank over F5(t) by two, whatever the dimension over F5.
        if (!direct && free_cols.size() >= 2) {
            row v = solve(0), q = quad(v);
            bool rank_one = true;
            for (int col : free_cols) {
                row w = solve(col);
                for (int i = 0; i <= A + max(B, d + A - s); ++i) {
                    int u = 0, h0 = 0;
                    for (int k = max(0, i - max(B, d + A - s)); k <= min(A, i); ++k) {
                        if (i - k <= B)
                            u += v[k] * w[iz + i - k] - w[k] * v[iz + i - k];
                        if (i - k <= d + A - s)
                            h0 += v[k] * w[iy + i - k] - w[k] * v[iy + i - k];
                    }
                    if (u % 5 || h0 % 5) {
                        rank_one = false;
                        break;
                    }
                }
                if (!rank_one) {
                    row g = quad(w);
                    for (int i = 0; i < n; ++i)
                        w[i] = (w[i] + v[i]) % 5;
                    row h = quad(w);
                    for (int i = 0; i < int(h.size()); ++i)
                        h[i] = (h[i] + 10 - g[i] - q[i]) % 5;
                    // h^2 - 4qg, where -4=1 in F5.
                    row disc(2 * q.size() - 1);
                    for (int i = 0; i < int(disc.size()); ++i)
                        disc[i] = (mul_at(h, h, i) + mul_at(q, g, i)) % 5;
                    if (!is_square(disc)) {
                        rank2++;
                        return;
                    }
                    break;
                }
            }
            if (rank_one && any_of(q.begin(), q.end(), [](int x) { return x != 0; })) {
                rank1++;
                return;
            }
        }
        row v(n);
        v[0] = 1;
        do {
            ++points;
            for (int i = int(piv.size()) - 1; i >= 0; --i) {
                int w = m[i][0];
                for (int j = piv[i] + 1; j < n; ++j)
                    w += m[i][j] * v[j];
                v[piv[i]] = 4 * w % 5;
            }
            if (v[A] && v[iz]) {
                row q = quad(v);
                if (all_of(q.begin(), q.end(), [](int x) { return !x; })) {
                    // s must be the actual minimum order of x and y.
                    int k = s + d + p;
                    row a(v.begin(), v.begin() + iz), z(v.begin() + iz, v.begin() + iy);
                    int x0 = (c * get(a, k) + mul_at(H, a, k - l) + mul_at(H, z, k)) % 5;
                    if (x0 || v[iy]) {
                        hits++;
                        cout << "HIT " << d << " " << l << " " << p << " " << c << " " << show(J)
                             << " " << s << " " << show(a) << " " << show(z) << endl;
                    }
                }
            }
            size_t i = 0;
            while (i < free_cols.size() && ++v[free_cols[i]] == 5) {
                v[free_cols[i]] = 0;
                ++i;
            }
            if (i == free_cols.size())
                break;
        } while (true);
    }
    // A homogeneous relaxation for a rectangle of values of (s, A).
    // Each row acts on a,z. Its last column represents a(0)=1.
    bool possible(int low, int high, int a0, int a1, int b, int sign) const {
        int n = a1 + 1 + b + 1;
        int start = 2 * b - 2 * l + d - a0 + 1;
        // Fewer rows than variables. It is safe to subdivide immediately.
        if (d + p + low + max(0, l - high - start) < n - 1)
            return true;
        filters++;
        vector<vector<unsigned char>> piv(n);
        auto add = [&](int i, bool match) {
            vector<unsigned char> r(n);
            for (int j = 0; j <= a1; ++j) {
                int k = d + p + i - j;
                int v = get(H, k - l) + (k == 0 ? c : 0);
                if (match)
                    v = sign * v + get(U, d + j - i);
                r[j == 0 ? n - 1 : j - 1] = v % 5;
            }
            for (int j = 0; j <= b; ++j) {
                int v = get(H, d + p + i - j);
                if (match)
                    v = sign * v + get(W, d - l + j - i);
                r[a1 + j] = v % 5;
            }
            for (int j = 0; j < n; ++j)
                if (r[j]) {
                    if (j == n - 1)
                        return false;
                    const auto &q = piv[j];
                    if (q.empty()) {
                        piv[j] = move(r);
                        return true;
                    }
                    int w = 5 - r[j] * inv(q[j]) % 5;
                    for (int k = j + 1; k < n; ++k)
                        r[k] = (r[k] + w * q[k]) % 5;
                }
            return true;
        };
        for (int i = -d - p; i < low; ++i)
            if (!add(i, false))
                return false;
        for (int i = l - high - 1; i >= start; --i)
            if (!add(i, true))
                return false;
        return true;
    }
    void rectangle(int low, int high, int a0, int a1, int sign) {
        a0 = max(a0, low + p - d);
        a1 = min(a1, l + p + high);
        if (a0 > a1)
            return;
        int b = min({l - 1, (l - 1) / 2 + high, l + p + 2 * high - a0});
        if (b < 0)
            return;
        if (!direct && !possible(low, high, a0, a1, b, sign))
            return;
        if (low == high && a0 == a1) {
            block(low, a0, b, sign);
            return;
        }
        if (high - low > a1 - a0) {
            int m = low + (high - low) / 2;
            rectangle(low, m, a0, a1, sign);
            rectangle(m + 1, high, a0, a1, sign);
        } else {
            int m = (a0 + a1) / 2;
            rectangle(low, high, a0, m, sign);
            rectangle(low, high, m + 1, a1, sign);
        }
    }
    void run() {
        for (int sign : {2, 3})
            rectangle(-(l - 1) / 2, l / 2, 0, l + p + l / 2, sign);
    }
};
row readpoly(string s) {
    row a;
    for (char ch : s) {
        check(ch >= '0' && ch < '5');
        a.push_back(ch - '0');
    }
    return a;
}
int main(int argc, char **argv) {
    if (argc == 2 && string(argv[1]) == "--direct")
        direct = true;
    else if (argc == 2 && string(argv[1]) == "--self-test") {
        // l=d controls outside the strict interval. Three positive cases.
        for (bool slow : {false, true}) {
            direct = slow;
            hits = 0;
            for (int p = 1; p <= 4; p++)
                for (int c = 1; c <= 4; c++)
                    conic(1, 1, p, c, {1}, {1, 1}).run();
            check(hits == 3);
        }
        check(is_square({0, 0, 4, 4, 1}) && !is_square({1, 0, 1}));
        cout << "Controls passed in both modes." << endl;
        return 0;
    } else
        check(argc == 1);
    string line;
    int count = 0;
    while (getline(cin, line)) {
        if (line.empty())
            continue;
        istringstream input(line);
        int d, l, lo, hi, step;
        string J, H, extra;
        check(bool(input >> d >> l >> lo >> hi >> step >> J >> H) && !(input >> extra));
        check(1 <= d && d <= l && l <= 2 * d && d <= 2000 && lo >= 1 && lo <= hi && hi <= 3 * l &&
              (step == 1 || step == 2));
        for (int p = lo; p <= hi; p += step)
            for (int c = 1; c <= 4; c++)
                conic(d, l, p, c, readpoly(J), readpoly(H)).run();
        cout << "Row " << ++count << " " << line << " | " << filters << " " << systems << " "
             << nonempty << " " << maximum << " " << rank1 << " " << rank2 << " " << points << " "
             << hits << endl;
    }
    check(cin.eof() && count > 0);
    return hits ? 2 : 0;
}
