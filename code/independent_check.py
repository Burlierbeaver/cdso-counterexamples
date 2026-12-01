"""INDEPENDENT re-verification (different enumeration, exact/interval arithmetic).
Enumeration: every connected graph with cyclomatic number l = a spanning tree + l extra edges.
We take every non-isomorphic tree on n vertices (networkx) and add every l-subset of non-edges.
Requires: Python 3.9+, networkx, sympy, mpmath.
Usage:
  python3 independent_check.py exact                  # closed forms (symbolic), interval enclosures, identities
  python3 independent_check.py census 5 8 3,4         # n = 5..8, l in {3,4}   (Table 2 rows)
  python3 independent_check.py census 8 8 5           # (n,l) = (8,5)
  python3 independent_check.py census 4 13 1          # unicyclic, n <= 13     (Table 3)  ~1-3 min
  python3 independent_check.py census 5 10 2          # bicyclic, n <= 10                 ~1-3 min
  python3 independent_check.py census 9 9 3           # (n,l) = (9,3)
"""
import itertools, sys
from collections import defaultdict
import networkx as nx
import sympy as sp
from mpmath import iv, mp

def cdso_sym(G):
    d = dict(G.degree()); return sum(sp.sqrt(d[u]**2 + d[v]**2) / max(d[u], d[v]) for u, v in G.edges())
def hso_sym(G):
    d = dict(G.degree()); return sum(sp.sqrt(d[u]**2 + d[v]**2) / min(d[u], d[v]) for u, v in G.edges())
def cdso_f(G):
    d = dict(G.degree()); return sum(((d[u]**2 + d[v]**2) ** 0.5) / max(d[u], d[v]) for u, v in G.edges())
def hso_f(G):
    d = dict(G.degree()); return sum(((d[u]**2 + d[v]**2) ** 0.5) / min(d[u], d[v]) for u, v in G.edges())

def graphs(n, l):
    for T in nx.nonisomorphic_trees(n):
        non = [e for e in itertools.combinations(range(n), 2) if not T.has_edge(*e)]
        for extra in itertools.combinations(non, l):
            G = T.copy(); G.add_edges_from(extra); yield G

def extremes(n, l):
    """returns dict key -> (value, [graphs attaining within 1e-9]) ; dedup by isomorphism"""
    R = {}
    def offer(key, val, G, sense):
        if key not in R or (val < R[key][0] - 1e-9 if sense < 0 else val > R[key][0] + 1e-9):
            R[key] = [val, [G]]
        elif abs(val - R[key][0]) <= 1e-9:
            if not any(nx.is_isomorphic(G, H) for H in R[key][1]): R[key][1].append(G)
    for G in graphs(n, l):
        c, h = cdso_f(G), hso_f(G)
        degs = [d for _, d in G.degree()]
        dom = max(degs) == n - 1
        offer('cdmin', c, G, -1); offer('cdmax', c, G, +1); offer('hsmin', h, G, -1); offer('hsmax', h, G, +1)
        offer('cdmin_dom' if dom else 'cdmin_nodom', c, G, -1)
        if set(degs) <= {2, 3}: offer('cdmax23', c, G, +1)
    return R

def H(n):
    G = nx.Graph(); G.add_edges_from([('h','t'),('h','s'),('t','s'),('t','p')] + [('h', i) for i in range(n-4)]); return G
def Splus(n):
    G = nx.star_graph(n-1); G.add_edge(1, 2); return G
def Gn(n):
    G = nx.Graph(); G.add_edges_from([('a','b'),('a','c'),('b','c'),('a','p')])
    path = ['b'] + ['x%d' % i for i in range(1, n-3)] + ['c']; nx.add_path(G, path); return G

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'exact':
        n = sp.symbols('n', positive=True, integer=True)
        # Lemma 3.1 closed forms vs symbolic computation on the actual graphs
        for k in range(5, 16):
            assert sp.simplify(cdso_sym(Splus(k)) - ((k-3)*sp.sqrt(1+sp.Rational(1,(k-1)**2)) + 2*sp.sqrt(1+sp.Rational(4,(k-1)**2)) + sp.sqrt(2))) == 0
            assert sp.simplify(cdso_sym(H(k)) - ((k-4)*sp.sqrt(1+sp.Rational(1,(k-2)**2)) + sp.sqrt(1+sp.Rational(9,(k-2)**2)) + sp.sqrt(1+sp.Rational(4,(k-2)**2)) + sp.sqrt(13)/3 + sp.sqrt(10)/3)) == 0
            assert sp.simplify(cdso_sym(Gn(k)) - ((k-2)*sp.sqrt(2) + sp.sqrt(10)/3 + 2*sp.sqrt(13)/3)) == 0
            assert Gn(k).number_of_edges() == k+1 and nx.is_connected(Gn(k)) and Gn(k).number_of_nodes() == k
            assert H(k).number_of_edges() == k and nx.is_connected(H(k)) and max(d for _, d in H(k).degree()) == k-2
        print("Lemma 3.1 and CDSO(G_n) closed forms: exact symbolic match for n = 5..15")
        # rigorous interval check of Delta_n > 0 for n = 7, 8, 9 (and sign for 5, 6)
        iv.dps = 50
        def delta_iv(k):
            s = lambda c, x: iv.sqrt(1 + iv.mpf(c)/iv.mpf(x)**2)
            S = (k-3)*s(1, k-1) + 2*s(4, k-1) + iv.sqrt(2)
            Hh = (k-4)*s(1, k-2) + s(9, k-2) + s(4, k-2) + iv.sqrt(13)/3 + iv.sqrt(10)/3
            return S - Hh
        for k in range(5, 10):
            D = delta_iv(k); print("  interval Delta_%d = [%s, %s]" % (k, mp.nstr(D.a, 12), mp.nstr(D.b, 12)))
        assert all(delta_iv(k).a > 0 for k in (7, 8, 9)) and all(delta_iv(k).b < 0 for k in (5, 6))
        # tail bound: Delta_n > c0 - (n+9)/(2(n-2)^2) and c0 > 19/128 rigorously
        c0 = iv.mpf(1) + iv.sqrt(2) - (iv.sqrt(13) + iv.sqrt(10))/3
        print("  c0 in [%s, %s];  19/128 = %s" % (mp.nstr(c0.a, 15), mp.nstr(c0.b, 15), 19/128))
        assert c0.a > iv.mpf(19)/128
        # the analytic tail inequality, symbolically: upper bound of CDSO(H_n) and lower bound of CDSO(S_n^+)
        x = sp.symbols('x', positive=True)
        f = (x + 9) / (2*(x - 2)**2)
        assert sp.simplify(sp.diff(f, x) - (-(x + 20) / (2*(x - 2)**3))) == 0
        print("  d/dn (n+9)/(2(n-2)^2) = -(n+20)/(2(n-2)^3) < 0 for n > 2  (monotone decreasing)")
        # Theorem 4.2 constant
        gap = sp.sqrt(2) + sp.sqrt(10)/3 - 2*sp.sqrt(13)/3
        assert sp.expand((3*sp.sqrt(2) + sp.sqrt(10))**2) == 28 + 12*sp.sqrt(5)
        print("  gap =", sp.N(gap, 20), "; (3sqrt2+sqrt10)^2 = 28+12sqrt5 = 28+6sqrt20 ; 12sqrt5 > 24 <=> sqrt5 > 2 :", sp.sqrt(5) > 2)
        # Lemma 4.1: non-adjacent value smaller by 2sqrt2 - 2sqrt13/3 > 0
        print("  Lemma 4.1 difference 2sqrt2 - 2sqrt13/3 =", sp.N(2*sp.sqrt(2) - 2*sp.sqrt(13)/3, 15))
        print("  sqrt2 - sqrt10/3 =", sp.N(sp.sqrt(2) - sp.sqrt(10)/3, 10))
    elif mode == 'census':
        lo, hi, ls = int(sys.argv[2]), int(sys.argv[3]), [int(x) for x in sys.argv[4].split(',')]
        for l in ls:
            for n in range(lo, hi+1):
                if n*(n-1)//2 < n - 1 + l: continue
                R = extremes(n, l)
                def show(k):
                    if k not in R: return 'none'
                    v, gs = R[k]; return "%.6f x%d %s" % (v, len(gs), [sorted((d for _, d in g.degree()), reverse=True) for g in gs])
                line = "n=%2d l=%d | cdmin_dom %s | cdmin_nodom %s" % (n, l, show('cdmin_dom'), show('cdmin_nodom'))
                if l == 1:
                    line += " | H_n is a minimiser: %s" % (n >= 5 and any(nx.is_isomorphic(g, H(n)) for g in R['cdmin'][1]))
                if l == 2 and n >= 5:
                    line += " | cdmax %s | max23 %s | G_n is a maximiser: %s" % (show('cdmax'), show('cdmax23'), any(nx.is_isomorphic(g, Gn(n)) for g in R['cdmax'][1]))
                if l >= 3:
                    line += " | cdmax %s | max23 %s" % (show('cdmax'), show('cdmax23'))
                hsmax_dom = all(max(d for _, d in g.degree()) == n-1 for g in R['hsmax'][1])
                hsmin_23 = all(set(d for _, d in g.degree()) <= {2, 3} for g in R['hsmin'][1])
                line += " | HSOmax all dom: %s | HSOmin all {2,3}: %s" % (hsmax_dom, hsmin_23)
                print(line, flush=True)
