"""Verification code for:
  "Counterexamples to two extremal claims for the complementary diminished Sombor index"
Refuting the two statements in the Concluding Remarks of
  A. M. Albalahi, S. Das, A. Ali, J. Barman, A. E. Hamza,
  "On the Hyperbolic Sombor Index and Its Counterpart", arXiv:2510.24809 (2025).

CDSO(G) = sum_{uv in E} sqrt(d(u)^2+d(v)^2) / max{d(u),d(v)}
HSO(G)  = sum_{uv in E} sqrt(d(u)^2+d(v)^2) / min{d(u),d(v)}
Class G(n,l): connected graphs of order n and cyclomatic number l = m - n + 1.

Requires: Python 3.9+, networkx (only for the graph atlas, n <= 7).  Runtime ~5 s.
Usage:    python3 verify_cdso_counterexamples.py
"""
import math
from collections import defaultdict
from decimal import Decimal, getcontext
import networkx as nx

getcontext().prec = 60
D = Decimal

# ---------------------------------------------------------------- enumeration
def atlas_graphs():
    out = defaultdict(list)
    for G in nx.graph_atlas_g():
        n = G.number_of_nodes()
        if n == 0: continue
        m = [0]*n
        for u, v in G.edges(): m[u] |= 1 << v; m[v] |= 1 << u
        out[n].append(tuple(m))
    return out

def extend_all(glist):
    """All graphs on n+1 vertices (with repetitions up to isomorphism): every
    graph on n+1 vertices arises from some graph on n vertices plus a new vertex."""
    n = len(glist[0])
    for g in glist:
        for S in range(1 << n):
            m = list(g) + [S]
            for u in range(n):
                if S >> u & 1: m[u] |= 1 << n
            yield tuple(m)

def connected(m):
    n = len(m); seen = fr = 1
    while fr:
        nb = 0; f = fr
        while f:
            low = f & -f; f ^= low; nb |= m[low.bit_length()-1]
        fr = nb & ~seen; seen |= nb
    return seen == (1 << n) - 1

def indices(m):
    n = len(m); deg = [bin(x).count('1') for x in m]; cd = hs = 0.0
    for u in range(n):
        for v in range(u+1, n):
            if m[u] >> v & 1:
                s = math.hypot(deg[u], deg[v]); cd += s/max(deg[u], deg[v]); hs += s/min(deg[u], deg[v])
    return deg, cd, hs

# ---------------------------------------------------------------- Part A: exhaustive census n <= 8
def census(maxn=8):
    G = atlas_graphs()
    rows = []
    for n in range(4, maxn+1):
        src = G[n] if n <= 7 else extend_all(G[7])
        best = defaultdict(lambda: defaultdict(lambda: None))
        for g in src:
            if not connected(g): continue
            l = sum(bin(x).count('1') for x in g)//2 - n + 1
            deg, cd, hs = indices(g)
            dom = (n-1) in deg
            b = best[l]
            def upd(key, val, better):
                if b[key] is None or better(val, b[key][0]): b[key] = (val, sorted(deg))
            upd('cdmin_dom' if dom else 'cdmin_nodom', cd, lambda a, c: a < c - 1e-12)
            upd('hsmax_dom' if dom else 'hsmax_nodom', hs, lambda a, c: a > c + 1e-12)
            upd('cdmax', cd, lambda a, c: a > c + 1e-12)
            if set(deg) <= {2, 3}: upd('cdmax23', cd, lambda a, c: a > c + 1e-12)
            upd('hsmin', hs, lambda a, c: a < c - 1e-12)
            if set(deg) <= {2, 3}: upd('hsmin23', hs, lambda a, c: a < c - 1e-12)
        for l in sorted(best):
            rows.append((n, l, dict(best[l])))
    return rows

# ---------------------------------------------------------------- Part B: the unicyclic family
def f(c, x):          # sqrt(x^2 + c)/x  computed to 60 digits
    x = D(x); return (x*x + D(c)).sqrt()/x

def cdso_star_plus(n):     # S_n^+ : star K_{1,n-1} plus one edge between two leaves
    a = n - 1
    return (n-3)*f(1, a) + 2*f(4, a) + D(2).sqrt()

def cdso_H(n):             # H_n : hub h adjacent to t, s and n-4 leaves; triangle h t s; pendant p at t
    b = n - 2
    return (n-4)*f(1, b) + f(9, b) + f(4, b) + D(13).sqrt()/3 + D(10).sqrt()/3

def build_H(n):
    # vertices: 0=h, 1=t, 2=s, 3=p, 4..n-1 leaves of h
    m = [0]*n
    def add(a, b): m[a] |= 1 << b; m[b] |= 1 << a
    add(0, 1); add(0, 2); add(1, 2); add(1, 3)
    for v in range(4, n): add(0, v)
    return tuple(m)

def build_star_plus(n):
    m = [0]*n
    def add(a, b): m[a] |= 1 << b; m[b] |= 1 << a
    for v in range(1, n): add(0, v)
    add(1, 2); return tuple(m)

# ---------------------------------------------------------------- Part C: the bicyclic family
def build_G(n):
    # triangle a=0,b=1,c=2 ; pendant p=3 at a ; path b - x_1 - ... - x_k - c, k = n-4 >= 1
    m = [0]*n
    def add(a, b): m[a] |= 1 << b; m[b] |= 1 << a
    add(0, 1); add(0, 2); add(1, 2); add(0, 3)
    xs = list(range(4, n)); add(1, xs[0]); add(xs[-1], 2)
    for i in range(len(xs)-1): add(xs[i], xs[i+1])
    return tuple(m)

def cdso_G(n):
    return (n-2)*D(2).sqrt() + D(10).sqrt()/3 + 2*D(13).sqrt()/3

def cdso_max23_bicyclic(n):
    return (n-3)*D(2).sqrt() + 4*D(13).sqrt()/3

if __name__ == '__main__':
    print("=== Part A: exhaustive census of connected graphs, 4 <= n <= 8 ===")
    print(" n  l | min CDSO (dom. vertex) | min CDSO (no dom.) | Claim-1 | max CDSO [degs of maximiser] | max CDSO over {2,3}-graphs | Claim-2")
    for n, l, b in census(8):
        c1 = '-'
        if b.get('cdmin_nodom') and b.get('cdmin_dom'):
            c1 = 'FAILS' if b['cdmin_nodom'][0] < b['cdmin_dom'][0] - 1e-9 else 'ok'
        elif b.get('cdmin_nodom') and not b.get('cdmin_dom'):
            c1 = 'FAILS(no dom. graph)'
        c2 = '-'
        if l >= 2:
            ok23 = b.get('cdmax23') and abs(b['cdmax23'][0] - b['cdmax'][0]) < 1e-9
            c2 = 'ok' if ok23 else 'FAILS'
        fmt = lambda k: ('%.6f' % b[k][0]) if b.get(k) else '   n/a  '
        if l <= 5:
            print("%2d %2d |  %s  |  %s  | %-7s | %s %s | %s | %s" % (n, l, fmt('cdmin_dom'), fmt('cdmin_nodom'), c1,
                  fmt('cdmax'), b['cdmax'][1], fmt('cdmax23'), c2))
    # HSO halves of the claims, for completeness
    hs1 = [(n, l) for n, l, b in census(8) if b.get('hsmax_nodom') and (not b.get('hsmax_dom') or b['hsmax_nodom'][0] > b['hsmax_dom'][0] + 1e-9)]
    print("HSO-maximiser-has-dominating-vertex fails for (n,l):", hs1 if hs1 else "none (n <= 8)")

    print("\n=== Part B: unicyclic family, CDSO(H_n) < CDSO(S_n^+) ===")
    for n in (5, 6, 7, 8, 9, 10, 20, 100):
        assert abs(D(indices(build_H(n))[1]) - cdso_H(n)) < D('1e-9')
        assert abs(D(indices(build_star_plus(n))[1]) - cdso_star_plus(n)) < D('1e-9')
        print("  n=%4d  CDSO(S_n^+)=%.12f  CDSO(H_n)=%.12f  diff=%+.12f" % (n, cdso_star_plus(n), cdso_H(n), cdso_star_plus(n)-cdso_H(n)))
    assert all(cdso_star_plus(n) > cdso_H(n) for n in range(7, 20001))
    print("  CDSO(S_n^+) - CDSO(H_n) > 0 verified for all 7 <= n <= 20000 (60-digit arithmetic)")
    c0 = 1 + D(2).sqrt() - (D(13).sqrt() + D(10).sqrt())/3
    print("  constant c0 = 1 + sqrt2 - (sqrt13+sqrt10)/3 = %.12f ; tail bound c0 - (n+9)/(2(n-2)^2) at n=10: %.6f" % (c0, c0 - D(19)/D(128)))
    print("  limit of difference as n -> inf: %.12f" % (cdso_star_plus(10**8) - cdso_H(10**8)))

    print("\n=== Part C: bicyclic family, CDSO(G_n) > max CDSO over {2,3}-degree bicyclic graphs ===")
    for n in (5, 6, 7, 8, 12, 50):
        g = build_G(n); deg = indices(g)[0]
        assert connected(g) and sum(deg)//2 == n+1
        assert abs(D(indices(g)[1]) - cdso_G(n)) < D('1e-9')
        print("  n=%3d  CDSO(G_n)=%.12f  max over {2,3}=%.12f  gap=%.12f  min deg(G_n)=%d" % (n, cdso_G(n), cdso_max23_bicyclic(n), cdso_G(n)-cdso_max23_bicyclic(n), min(deg)))
    gap = D(2).sqrt() + D(10).sqrt()/3 - 2*D(13).sqrt()/3
    print("  gap = sqrt2 + sqrt10/3 - 2 sqrt13/3 = %.15f (independent of n);  exact check: (3sqrt2+sqrt10)^2 - (2sqrt13)^2 = 6sqrt20 - 24 = %.6f > 0" % (gap, 6*D(20).sqrt()-24))
