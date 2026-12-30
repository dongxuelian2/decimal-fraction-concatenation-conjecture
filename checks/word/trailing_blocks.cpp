// Exhaustive DD and A1 check at fixed trailing denominator lengths.
// See proofs/word-trailing-blocks.md for the coverage argument.
// g++ -std=c++17 -O3 trailing_blocks.cpp -lgmpxx -lgmp -o trailing_blocks

#include <gmpxx.h>
#include <algorithm>
#include <cmath>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using U = std::uint64_t;
using Z = mpz_class;
using Triple = std::array<U, 3>;
using Row = std::array<Z, 4>;      // a1, a2, a3, H
using Basis = std::array<Row, 3>;
using Form = std::array<Z, 3>;     // values of a linear form on the basis

Z big(U x) {
    // Also works with the 32-bit unsigned long of Win64.
    return (Z(static_cast<unsigned long>(x >> 32)) << 32)
         + static_cast<unsigned long>(x & 0xffffffff);
}

U pow_ui(U b, unsigned n) {
    U r = 1;
    while (n--) r *= b;
    return r;
}

int digits(U x) {
    int n = 0;
    do { x /= 10; ++n; } while (x);
    return n;
}

int depth(U x, U p) {
    int e = 0;
    while (x % p == 0) { ++e; x /= p; }
    return e;
}

Z floor_div(const Z& a, const Z& b) {
    Z r;
    mpz_fdiv_q(r.get_mpz_t(), a.get_mpz_t(), b.get_mpz_t());
    return r;
}

Z nearest(const Z& a, const Z& b) {
    return floor_div(2*a + b, 2*b);
}

Z square(const Z& x) { return x*x; }

Z gcd_z(const Z& x, const Z& y) {
    Z d;
    mpz_gcd(d.get_mpz_t(), x.get_mpz_t(), y.get_mpz_t());
    return d;
}

Z mod(const Z& x, const Z& m) {
    Z r;
    mpz_mod(r.get_mpz_t(), x.get_mpz_t(), m.get_mpz_t());
    return r;
}

Z inverse(const Z& x, const Z& m) {
    Z r;
    if (!mpz_invert(r.get_mpz_t(), x.get_mpz_t(), m.get_mpz_t()))
        throw std::logic_error("noninvertible pivot");
    return r;
}

struct Stats {
    U divisors = 0, kept = 0;
    U rows[2] = {}, lattices = 0, pairs = 0;
    U max_pairs = 0;
};

struct Prime {
    U p;
    int e2, e3, e12;
};

struct Restriction {
    Row plus, minus;
    Z modulus;
};

struct Den {
    Triple b;
    int m[3];
    Z beta, q, h, D;
    std::array<Z, 3> d;
    std::vector<Restriction> choices;
    int vQ, v3, vq;
};

Z sqrt_minus_one(U p, const Z& power) {
    if (p % 4 != 1) throw std::logic_error("nonsplit prime");
    Z z = 2, r, P = big(p);
    do {
        mpz_powm_ui(r.get_mpz_t(), z.get_mpz_t(), (p-1)/4, P.get_mpz_t());
        ++z;
    } while (mod(r*r + 1, P) != 0);
    while (P < power) {
        P *= P;
        r = mod(r - (r*r+1)*inverse(2*r, P), P);
    }
    return mod(r, power);
}

// Each p-power congruence is imposed on the current lattice.
void intersect(Basis& V, const Row& c, const Z& m) {
    Form a;
    Z g = m;
    int k = -1;
    for (int i=0; i<3; ++i) {
        for (int j=0; j<4; ++j) a[i] += V[i][j]*c[j];
        Z t = gcd_z(a[i], m);
        if (t < g) { k = i; g = t; }
    }
    if (k < 0) return;
    Z step = m/g, inv = inverse(a[k]/g, step);
    for (int i=0; i<3; ++i) if (i != k) {
        Z t = mod((a[i]/g)*inv, step);
        if (2*t > step) t -= step;
        for (int j=0; j<4; ++j) V[i][j] -= t*V[k][j];
    }
    for (Z& x : V[k]) x *= step;
}

bool forced_nonunit(const Den& d, const Basis& V) {
    for (int j=0; j<3; ++j) {
        Z g = big(d.b[j]);
        for (const Row& x : V) {
            g = gcd_z(g, x[j]);
            if (g == 1) break;
        }
        if (g != 1) return true;
    }
    return false;
}

Z dot(const Form& x, const Form& y) {
    return x[0]*y[0] + x[1]*y[1] + x[2]*y[2];
}

// Exact rank-three reduction. Only unimodular operations are used.
void reduce_exact(Basis& V, std::array<Form,3>& A) {
    auto swap_rows = [&](int i, int j) {
        std::swap(V[i], V[j]);
        std::swap(A[i], A[j]);
    };
    auto subtract = [&](int i, int j, const Z& t) {
        if (t == 0) return;
        for (int l=0; l<3; ++l) A[i][l] -= t*A[j][l];
        for (int l=0; l<4; ++l) V[i][l] -= t*V[j][l];
    };
    for (;;) {
        Z a = dot(A[0], A[0]);
        subtract(1, 0, nearest(dot(A[1], A[0]), a));
        Z b = dot(A[1], A[1]);
        if (b < a) { swap_rows(0,1); continue; }
        Z c = dot(A[0], A[1]);
        Z g = a*b - c*c;
        subtract(2, 1, nearest(a*dot(A[2], A[1]) - c*dot(A[2], A[0]), g));
        subtract(2, 0, nearest(dot(A[2], A[0]), a));
        if (4*(a*dot(A[2], A[2]) - square(dot(A[2], A[0]))) >= 3*g) break;
        swap_rows(1,2);
    }
}

// Only the choice of integer row operations uses floating point.
// Exact rows determine both the lattice and the final coefficient box.
void reduce(Basis& V, std::array<Form,3>& A) {
    using RealRow = std::array<double,3>;
    std::array<RealRow,3> T;
    auto read_row = [&](int i) {
        for (int j=0; j<3; ++j) T[i][j] = A[i][j].get_d();
    };
    for (int j=0; j<3; ++j) read_row(j);
    auto inner = [](const RealRow& x, const RealRow& y) {
        return x[0]*y[0]+x[1]*y[1]+x[2]*y[2];
    };
    auto exchange = [&](int i, int j) {
        std::swap(T[i], T[j]);
        std::swap(V[i], V[j]);
        std::swap(A[i], A[j]);
    };
    auto subtract = [&](int i, int j, double f) {
        if (!(std::abs(f) < 1.e9)) return false;
        long t = std::lround(f);
        if (!t) return true;
        auto operation = t > 0 ? mpz_submul_ui : mpz_addmul_ui;
        for (int l=0; l<3; ++l)
            operation(A[i][l].get_mpz_t(), A[j][l].get_mpz_t(), std::abs(t));
        for (int l=0; l<4; ++l)
            operation(V[i][l].get_mpz_t(), V[j][l].get_mpz_t(), std::abs(t));
        read_row(i);
        return true;
    };
    for (int step=0; step<80; ++step) {
        double a = inner(T[0],T[0]);
        if (!subtract(1,0,inner(T[1],T[0])/a)) break;
        double b = inner(T[1],T[1]);
        if (b < a) { exchange(0,1); continue; }
        auto project = [&](int i) {
            RealRow r = T[i];
            double f = inner(r,T[0])/a;
            for (int l=0; l<3; ++l) r[l] -= f*T[0][l];
            return r;
        };
        RealRow u = project(1);
        double g = inner(u,u);
        if (!subtract(2,1,inner(u,T[2])/g)) break;
        if (!subtract(2,0,inner(T[2],T[0])/a)) break;
        RealRow r = project(2);
        if (inner(r,r) >= 0.75*g) return;
        exchange(1,2);
    }
    reduce_exact(V,A);
}

// Take the tighter of the digit box and the box for a2, a3, H-y_i.
Form coefficient_bounds(const Den& d, Basis& V, const Form& upper,
                        int i, const Z& gap) {
    bool use_gap = gap*d.D < upper[0]*upper[1]*upper[2]*d.h;
    Z s = use_gap ? gap : upper[0];
    // upper[] consists of powers of ten.
    const Z& top = std::max(upper[1], upper[2]);
    Z scale = s*top;
    Z w1 = scale/upper[1], w2 = scale/upper[2];
    std::array<Form,3> A;
    for (int j=0; j<3; ++j) {
        Z x = use_gap ? Z(V[j][3] - d.d[i]*V[j][i]) : V[j][0];
        A[j] = {x*top, V[j][1]*w1, V[j][2]*w2};
    }
    reduce(V,A);
    Form B;
    Z det;
    for (int k=0; k<3; ++k) {
        const Form& x = A[(k+1)%3];
        const Form& y = A[(k+2)%3];
        Form z = {x[1]*y[2] - x[2]*y[1], x[2]*y[0] - x[0]*y[2],
                  x[0]*y[1] - x[1]*y[0]};
        if (k == 0) {
            det = abs(dot(A[0],z));
            if (det == 0) throw std::logic_error("singular box");
        }
        B[k] = scale*(abs(z[0])+abs(z[1])+abs(z[2]))/det;
    }
    for (int k=0; k<2; ++k)
        for (int j=k+1; j<3; ++j)
            if (B[j] < B[k]) {
                std::swap(B[j],B[k]);
                std::swap(V[j],V[k]);
            }
    return B;
}

Z pairing(const Den& d, const Row& x, const Row& y) {
    Z r = x[3]*y[3];
    for (int i=0; i<3; ++i) r -= square(d.d[i])*x[i]*y[i];
    return r;
}

// Do positive integral representatives of the projective point work?
void check_line(const Den& d, const Form& upper, Row x) {
    if (x[0] < 0) for (Z& t : x) t = -t;
    if (x[0] <= 0 || x[1] <= 0 || x[2] <= 0) return;
    Z divisor = gcd_z(x[0], gcd_z(x[1],x[2]));
    Z lo = 1, hi = upper[0];
    for (int j=0; j<3; ++j) {
        x[j] /= divisor;
        if (gcd_z(x[j],big(d.b[j])) != 1) return;
        lo = std::max(lo, Z((upper[j]/10+x[j]-1)/x[j]));
        hi = std::min(hi, Z((upper[j]-1)/x[j]));
        if (hi < lo) return;
    }
    while (lo <= hi && gcd_z(lo,d.q) != 1) ++lo;
    if (lo > hi) return;
    for (int j=0; j<3; ++j) x[j] *= lo;
    Z alpha = (x[0]*upper[1] + x[1])*upper[2] + x[2];
    Z radius2 = 0;
    for (int j=0; j<3; ++j) radius2 += square(d.d[j]*x[j]);
    if (square(d.q*alpha) != square(d.beta)*radius2)
        throw std::logic_error("spurious projective root");
    for (int j=0; j<3; ++j) std::cerr << x[j] << '/' << d.b[j] << ' ';
    std::cerr << '\n';
    throw std::runtime_error("exact lift found");
}

void solve(const Den& d, const Form& upper, const Basis& V,
           const Form& B, Stats& stats) {
    Z a = pairing(d,V[2],V[2]);
    if (a == 0) check_line(d,upper,V[2]);
    if (B[1] == 0) return;
    Z b0 = 2*pairing(d,V[0],V[2]), b1 = 2*pairing(d,V[1],V[2]);
    Z c0 = pairing(d,V[0],V[0]), c1 = 2*pairing(d,V[0],V[1]);
    Z c2 = pairing(d,V[1],V[1]);
    auto test = [&](const Z& u, const Z& v, const Z& disc) {
        if (a != 0 && !mpz_perfect_square_p(disc.get_mpz_t())) return;
        Z b = b0*u + b1*v;
        auto root = [&](const Z& num, const Z& den) {
            Row x;
            for (int j=0; j<4; ++j)
                x[j] = den*(u*V[0][j]+v*V[1][j]) + num*V[2][j];
            check_line(d,upper,x);
        };
        if (a == 0) {
            Z c = (c0*u + c1*v)*u + c2*v*v;
            if (b != 0) root(-c,b);
            else if (c == 0) throw std::logic_error("isotropic plane");
            return;
        }
        Z r = sqrt(disc);
        root(-b+r,2*a);
        if (r != 0) root(-b-r,2*a);
    };
    Z d2 = b1*b1 - 4*a*c2;
    test(0,1,d2);
    if (B[0] == 0) return;
    Z count = B[0]*(2*B[1]+1);
    if (count > big(UINT64_MAX)) throw std::overflow_error("pair count");
    U size = static_cast<U>(count.get_ui() & 0xffffffff)
           + (static_cast<U>(Z(count>>32).get_ui())<<32);
    stats.max_pairs = std::max(stats.max_pairs, size);
    stats.pairs += size;
    Z d0 = b0*b0 - 4*a*c0, d1 = 2*b0*b1 - 4*a*c1;
    Z twice = 2*d2;
    for (Z u=1; u<=B[0]; ++u) {
        Z disc = (d0*u-d1*B[1])*u + d2*B[1]*B[1];
        Z step = d1*u + d2*(1-2*B[1]);
        for (Z v=-B[1]; v<=B[1]; ++v) {
            test(u,v,disc);
            disc += step;
            step += twice;
        }
    }
}

void enumerate(const Den& d, const Form& upper, int i, const Z& gap,
               Basis V, size_t level, Stats& stats) {
    if (level > 0 && forced_nonunit(d,V)) return;
    Form B = coefficient_bounds(d, V, upper, i, gap);
    if (B[2] == 0) return;
    if (level < d.choices.size() && B[0]*(2*B[1]+1) > 150) {
        const auto& split = d.choices[level];
        for (const Row* c : {&split.plus, &split.minus}) {
            Basis W = V;
            intersect(W, *c, split.modulus);
            enumerate(d,upper,i,gap,W,level+1,stats);
        }
        return;
    }
    ++stats.lattices;
    solve(d,upper,V,B,stats);
}

bool norm_ok(Z delta) {
    if (delta <= 0) throw std::logic_error("nonpositive norm");
    auto first = mpz_scan1(delta.get_mpz_t(),0);
    if (mpz_tstbit(delta.get_mpz_t(),first+1)) return false;
    for (unsigned long p : {3,7,11,19,23,31,43,47,59,67,71,79,83,103,107,127,131}) {
        if (!mpz_divisible_ui_p(delta.get_mpz_t(),p)) continue;
        int e = 0;
        do { delta /= p; ++e; } while (mpz_divisible_ui_p(delta.get_mpz_t(),p));
        if (e%2) return false;
    }
    return true;
}

Basis initial(const Den& d, const Z& X, const Z& Y, int n3) {
    Basis V = {{{1,0,-X,0}, {0,1,-Y,0}, {0,0,d.D,d.h}}};
    for (int j=0; j<2; ++j) {
        Z r = nearest(-V[j][2],d.D);
        V[j][2] += r*d.D;
        V[j][3] += r*d.h;
    }
    int t = std::min(n3 + d.vq, d.m[2] + d.vQ) - d.v3;
    if (t > 0) {
        intersect(V, {0,0,-d.d[2],1}, Z(1)<<t);
        Z r = Z(1)<<((t+1)/2);
        intersect(V, {d.d[0],0,0,0}, r);
        intersect(V, {0,d.d[1],0,0}, r);
        if (t%2 == 0) intersect(V, {d.d[0],d.d[1],0,0}, 2*r);
    }
    return V;
}

void lengths(const Den& d, const std::vector<Z>& ten, Stats& stats) {
    int max_n = 6*std::max({d.m[0],d.m[1],d.m[2]})+4;
    Z beta2 = square(d.beta);
    for (int i : {1,2}) {
        int j = 3-i;
        for (int sj=1-d.m[j]; sj<=d.m[0]+1; ++sj) {
            int nj = d.m[j]+sj;
            int lo = std::max({sj+(i==2), 1-sj, 1-d.m[i]});
            for (int si=lo; si<=max_n-d.m[i]; ++si) {
                int ni=d.m[i]+si, n2=i==1 ? ni : nj, n3=i==1 ? nj : ni;
                const Z& X = ten[n2+n3];
                const Z& Y = ten[n3];
                Z high_j = d.d[j]*(ten[nj]-1);
                Z min_i = d.d[i]*ten[ni-1];
                Z high_1 = d.d[0]*(ten[d.m[0]+2-sj]-1);
                if (square(high_1)+square(high_j) < 2*min_i) break;
                if (!norm_ok(square(big(d.b[0])*X)+square(big(d.b[1])*Y)
                              +square(big(d.b[2]))-beta2)) continue;
                Basis V = initial(d,X,Y,n3);
                if (forced_nonunit(d,V)) continue;
                Z other_lo = square(d.d[j]*ten[nj-1]) + square(min_i);
                Z other_hi = square(high_j) + square(d.d[i]*(ten[ni]-1));
                for (int n1=std::max(1,d.m[0]-1-sj); n1<=d.m[0]+2-sj; ++n1) {
                    Z min_H_num = d.q*(ten[n1-1]*X + ten[n2+n3-1] + ten[n3-1]);
                    Z max_H_num = d.q*(ten[n1]*X-1);
                    Z high1 = square(d.d[0]*(ten[n1]-1));
                    if (square(min_H_num) > beta2*(high1+other_hi) ||
                        square(max_H_num) < beta2*(square(d.d[0]*ten[n1-1])+other_lo))
                        continue;
                    Z gap = (high1+square(high_j))/(2*min_i);
                    if (!gap) continue;
                    ++stats.rows[n3<=d.m[2]];
                    enumerate(d,{ten[n1],ten[n2],Y},i,gap,V,0,stats);
                }
            }
        }
    }
}

bool prepare(Den& d, const Z& beta, U q, const std::vector<Prime>& primes) {
    d.q = big(q);
    d.beta = beta;
    Z g = gcd_z(d.q,beta);
    d.h = d.q/g;
    d.D = beta/g;
    for (int j=0; j<3; ++j) d.d[j] = big(q/d.b[j]);
    d.v3 = depth(d.b[2],2);
    d.vq = depth(q,2);
    d.vQ = int(mpz_scan1(Z(beta-big(d.b[2])).get_mpz_t(),0)) - d.m[2];
    for (auto [p,e2,e3,limit] : primes) {
        int e[3] = {depth(d.b[0],p),e2,e3};
        int top = std::max({e[0],e[1],e[2]});
        int low = std::min({e[0],e[1],e[2]});
        int mid = e[0]+e[1]+e[2]-top-low;
        if (!top) continue;
        int v = 0;
        if (mpz_divisible_ui_p(beta.get_mpz_t(),p)) {
            Z z = beta;
            do { z /= static_cast<unsigned long>(p); ++v; }
            while (mpz_divisible_ui_p(z.get_mpz_t(),p));
        }
        if (top>mid && v<top) return false;
        if ((p==2 || p==5) && e3>0 && v>top) return false;
        if (p==2 && (top==mid || (top>=2 && mid==top-1 && low!=mid))) return false;
        if (top>mid) {
            int k = int(std::max_element(e,e+3)-e);
            int a = 2*(top-mid)-(p==2);
            if (p==2 && a==1) continue;
            Row x = {0,0,0,1}, y = x;
            x[k] = d.d[k];
            y[k] = -d.d[k];
            d.choices.push_back({x,y,big(pow_ui(p,a))});
        } else if (top>std::max(low,v)) {
            if (p%4!=1) return false;
            int k = int(std::min_element(e,e+3)-e);
            int i = (k+1)%3, j = (k+2)%3;
            Z M = big(pow_ui(p,2*(top-std::max(low,v))));
            Row x = {}, y = {};
            x[i] = y[i] = d.d[i];
            x[j] = sqrt_minus_one(p,M)*d.d[j];
            y[j] = -x[j];
            d.choices.push_back({x,y,M});
        }
    }
    std::sort(d.choices.begin(),d.choices.end(),[](const auto& x, const auto& y) {
        return x.modulus > y.modulus;
    });
    return true;
}

// The suffix, both trailing denominators and each prime power in
// their lcm have at most seven digits. Its divisors fit in 14 digits.
void process(U b2, U b3, int m2, int m3, const std::vector<int>& sieve,
             const std::vector<Z>& ten, Stats& stats) {
    U Y = pow_ui(10,m3), X = Y*pow_ui(10,m2), suffix = b2*Y+b3;
    std::vector<Prime> primes;
    std::vector<U> divisors = {1};
    U total = 1;
    for (U rem : {b2,b3,suffix}) {
        while (rem>1) {
            U p = sieve[rem];
            while (rem%p==0) rem/=p;
            if (std::any_of(primes.begin(),primes.end(),[p](const Prime& x) {
                return x.p==p;
            })) continue;
            int u=depth(b2,p), v=depth(b3,p), limit=std::max({u,v,depth(suffix,p)});
            primes.push_back({p,u,v,limit});
            total *= (limit+1);
            std::vector<U> next;
            U power = 1;
            for (int j=0; j<=limit; ++j, power*=p) {
                int a = std::min({u,v,j}), c = std::max({u,v,j}), b = u+v+j-a-c;
                if (p==2 && c>0 && (b==c || v==0 || (c>=2 && b==c-1 && a!=b))) continue;
                if (p!=2 && p!=5 && ((a<b && b<c) || (a<b && b==c && p%4==3))) continue;
                for (U t : divisors) next.push_back(t*power);
            }
            divisors.swap(next);
        }
    }
    stats.divisors += total;
    for (U b1 : divisors) {
        Z beta = big(b1)*big(X)+big(suffix);
        U q = std::lcm(std::lcm(b2,b3),b1);
        U common3 = pow_ui(3,depth(std::gcd(std::gcd(b2,b3),b1),3));
        U a = b1/common3%9, b = b2/common3%9, c = b3/common3%9;
        U res = (a*b+b*c+c*a)%9;
        if (res==3 || res==6) continue;
        Den d;
        d.b = {b1,b2,b3};
        d.m[0] = digits(b1);
        d.m[1] = m2;
        d.m[2] = m3;
        if (!prepare(d,beta,q,primes)) continue;
        ++stats.kept;
        lengths(d,ten,stats);
    }
}

void scan(int m2, int m3, int part=0, int parts=1) {
    if (m2<1 || m3<1 || m2>6 || m3>6 || m2+m3>7) throw std::invalid_argument("need 2 <= m2+m3 <= 7");
    if (part<0 || part>=parts) throw std::invalid_argument("need 0 <= part < parts");
    int end = int(pow_ui(10,m2+m3));
    std::vector<int> sieve(end);
    for (int p=2; p<end; ++p)
        if (!sieve[p]) for (int i=p; i<end; i+=p) sieve[i] = p;
    std::vector<Z> ten(2*(12*(m2+m3)+4)+1,1);
    for (size_t i=1; i<ten.size(); ++i) ten[i]=10*ten[i-1];
    Stats s;
    U end2 = pow_ui(10,m2), end3 = pow_ui(10,m3);
    int size = int((end2-end2/10)*(end3-end3/10));
    int begin = int(U(size)*part/parts);
    int finish = int(U(size)*(part+1)/parts);
#ifdef _OPENMP
#pragma omp parallel
#endif
    {
        Stats local;
#ifdef _OPENMP
#pragma omp for schedule(dynamic, 20)
#endif
        for (int index=begin; index<finish; ++index) {
            U b2 = end2/10 + index/(end3-end3/10);
            U b3 = end3/10 + index%(end3-end3/10);
            process(b2,b3,m2,m3,sieve,ten,local);
        }
#ifdef _OPENMP
#pragma omp critical
#endif
        {
            s.divisors += local.divisors;
            s.kept += local.kept;
            s.rows[0] += local.rows[0];
            s.rows[1] += local.rows[1];
            s.lattices += local.lattices;
            s.pairs += local.pairs;
            s.max_pairs = std::max(s.max_pairs, local.max_pairs);
        }
    }
    std::cout << m2 << ' ' << m3 << ' ' << s.divisors << ' ' << s.kept
              << ' ' << s.rows[0] << ' ' << s.rows[1] << ' ' << s.lattices
              << ' ' << s.pairs << ' ' << s.max_pairs;
    if (parts>1) std::cout << ' ' << part << ' ' << parts << ' ' << begin << ' ' << finish;
    std::cout << std::endl;
}

// Positive controls obtained by changing beta while preserving
// the last denominator digit. The ordinary scan always forms beta
// from the three denominators.
void self_test() {
    std::vector<Z> ten(50,1);
    for (size_t i=1; i<ten.size(); ++i) ten[i]=10*ten[i-1];
    for (int i : {0,1}) {
        Stats stats;
        Den d;
        d.b = i ? Triple{3,3,3} : Triple{3,1,2};
        d.m[0]=d.m[1]=d.m[2]=1;
        std::vector<Prime> primes = i ? std::vector<Prime>{{3,1,1,1}}
                                      : std::vector<Prime>{{3,0,0,1},{2,0,1,1}};
        if (!prepare(d,i ? 563 : 462,i ? 3 : 6,primes))
            throw std::logic_error("control rejected");
        try {
            lengths(d,ten,stats);
            throw std::logic_error("missed positive control");
        } catch (const std::runtime_error& ex) {
            if (std::string(ex.what())!="exact lift found") throw;
        }
    }
    std::cout << "Both synthetic controls found.\n";
}

int main(int argc, char** argv) {
    if (argc==2 && std::string(argv[1])=="--self-test") { self_test(); return 0; }
    std::cout << "m2 m3 divisors kept DD A1 lattices pairs max_pairs";
    if (argc == 5) std::cout << " part parts begin end";
    std::cout << std::endl;
    if (argc == 5) {
        int parts = std::stoi(argv[4]);
        if (parts<2) throw std::invalid_argument("use at least two parts");
        scan(std::stoi(argv[1]),std::stoi(argv[2]),std::stoi(argv[3]),parts);
    }
    else if (argc == 3) scan(std::stoi(argv[1]),std::stoi(argv[2]));
    else if (argc == 1) {
        for (int s=2; s<=7; ++s)
            for (int m=1; m<s; ++m) scan(m,s-m);
    } else throw std::invalid_argument("usage: trailing_blocks [m2 m3 [part parts] | --self-test]");
}
