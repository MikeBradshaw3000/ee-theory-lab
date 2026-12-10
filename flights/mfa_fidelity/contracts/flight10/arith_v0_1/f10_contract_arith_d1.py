"""f10_contract_arith_d1.py -- design arithmetic for Contract F10, draft 1 (2026-12-09).

Deterministic. It draws no random number, instantiates no stream key of the contract,
and executes no step of the lattice rule. It recomputes, from the declarations alone:
  A.1 rule constants, floors and floor candidates
  A.2 the three Student critical values (two independent routes)
  A.3 the analytic population answers of the thirteen planted cases
  A.4 the exact answers of the deterministic fixtures (integer and rational arithmetic)
  A.5 budgets, record sizes and the count of distinct stream keys
  A.6 two forecasts carried by reference from Part A draft 2 (mean-density closure; first-order D1)
Run:  python f10_contract_arith_d1.py > f10_contract_arith_d1_output.txt
"""
import math
import platform
import sys
from fractions import Fraction as Fr

import numpy as np

try:
    import scipy
    from scipy import stats as _st
except Exception:                                   # the second route still runs without scipy
    scipy = None; _st = None


def line(s=""):
    sys.stdout.write(s + "\n")


line("f10_contract_arith_d1 :: python %s, numpy %s, scipy %s, %s" % (
    platform.python_version(), np.__version__, getattr(scipy, "__version__", "absent"), platform.platform()))

# ----------------------------------------------------------------------------- A.1 rule constants
MU, DT = 0.2, 1
q = 1.0 - math.exp(-MU * DT)
ceiling = 1.0 / (1.0 + q)


def eta_ind(p):
    return -math.log(1.0 - q * p / (1.0 - p))


line("\n[A.1] rule constants (float64 on this machine; the canonical machine's floats are of record)")
line("q = 1 - exp(-mu*dt)            = %.17g  (hex %s)" % (q, q.hex()))
line("ceiling 1/(1+q)                = %.17g" % ceiling)
TARGETS = (0.25, 0.5)
GAINS = (0.0, 0.1, 0.2)
for p in TARGETS:
    e = eta_ind(p)
    line("eta_ind(%.2f)                 = %.17g  (hex %s)   target below ceiling: %s" % (p, e, e.hex(), p < ceiling))
    line("   candidates j*eta_ind/8, j=0..8: " + ", ".join("%.10f" % (j * e / 8) for j in range(9)))

# ----------------------------------------------------------------------------- A.2 critical values
DF = 23
_c = math.gamma((DF + 1) / 2) / (math.sqrt(DF * math.pi) * math.gamma(DF / 2))
_x, _w = np.polynomial.legendre.leggauss(200)


def t_cdf(x):
    """Student t CDF for 23 df by 200-point Gauss-Legendre quadrature of the density on [0, x] (x >= 0)."""
    h = 0.5 * x
    tt = h * (_x + 1.0)
    return 0.5 + h * float(np.sum(_w * _c * (1.0 + tt * tt / DF) ** (-(DF + 1) / 2)))


def t_quantile(prob):
    lo, hi = 0.0, 50.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if t_cdf(mid) < prob: lo = mid
        else: hi = mid
    return 0.5 * (lo + hi)


line("\n[A.2] Student critical values, 23 degrees of freedom")
CRIT = {}
for name, prob in (("ordinary 95%   t(23, .975)", 1 - 0.05 / 2),
                   ("ordering, 4    t(23, 1-.05/8)", 1 - 0.05 / 8),
                   ("matching, 10   t(23, 1-.05/20)", 1 - 0.05 / 20)):
    a = t_quantile(prob)
    b = float(_st.t.ppf(prob, DF)) if _st is not None else float("nan")
    CRIT[name] = a
    line("%-32s prob %.5f : quadrature+bisection %.12f | scipy %.12f | abs diff %.2e" % (name, prob, a, b, abs(a - b)))

# ----------------------------------------------------------------------------- lattice edges
MOORE = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def edges(L, M=None):
    M = L if M is None else M
    E = set()
    for r in range(L):
        for c in range(M):
            i = r * M + c
            for dr, dc in MOORE:
                j = ((r + dr) % L) * M + ((c + dc) % M)
                if i != j: E.add((min(i, j), max(i, j)))
    return sorted(E)


E8 = edges(8); E32 = edges(32)
N8 = 64
line("\n[edges] 8x8: |E| = %d (4N = %d);  32x32: |E| = %d (4N = %d)" % (len(E8), 4 * 64, len(E32), 4 * 1024))
E8set = set(E8)

# ----------------------------------------------------------------------------- A.3 planted answers
line("\n[A.3] analytic population answers of the thirteen planted cases (8x8, N = 64, |E| = 256)")
line("case | construction                         | D1         | D2          | D2a          | L1          | L4          | L16           | D3            | tol")


def show(case, label, D1, D2, Ls, tol):
    D2a = Fr(D2) / (N8 * (N8 - 1))
    D3 = sum(Ls, Fr(0)) / 3
    f = lambda z: "%.10g" % float(z)
    line("%4d | %-36s | %-10s | %-11s | %-12s | %-11s | %-11s | %-13s | %-13s | %s" % (
        case, label, f(D1), f(D2), f(D2a), f(Ls[0]), f(Ls[1]), f(Ls[2]), f(D3), tol))
    return (case, label, Fr(D1), Fr(D2), D2a, Ls, D3)


PLANTED = []
case = 0
for p in (Fr(1, 4), Fr(1, 2)):
    for r in (Fr(0), Fr(4, 5)):
        case += 1
        PLANTED.append(show(case, "independent Markov p=%s r=%s" % (p, r), Fr(0), Fr(0), [Fr(0)] * 3, ".002"))
for p in (Fr(1, 4), Fr(1, 2)):
    for th in (Fr(1, 2), Fr(1)):
        case += 1
        c = th * p * (1 - p)
        PLANTED.append(show(case, "shared iid mixture p=%s theta=%s" % (p, th), c, N8 * (N8 - 1) * c, [Fr(0)] * 3, ".005"))
for p in (Fr(1, 4), Fr(1, 2)):
    case += 1
    v = p * (1 - p); r = Fr(4, 5)
    PLANTED.append(show(case, "shared Markov p=%s r=4/5" % p, v, N8 * (N8 - 1) * v, [v * r ** 1, v * r ** 4, v * r ** 16], ".010"))


def pair_case(pairs, cov):
    d1 = sum((cov for a, b in pairs if (min(a, b), max(a, b)) in E8set), Fr(0)) / len(E8)
    d2 = 2 * len(pairs) * cov
    return d1, d2


local = [(r * 8 + 2 * k, r * 8 + 2 * k + 1) for r in range(8) for k in range(4)]
distant = [(r * 8 + c, (r + 4) * 8 + c) for r in range(4) for c in range(8)]
assert len(local) == 32 and len(distant) == 32
assert len({x for pr in local for x in pr}) == 64 and len({x for pr in distant for x in pr}) == 64
n_local_edges = sum((min(a, b), max(a, b)) in E8set for a, b in local)
n_dist_edges = sum((min(a, b), max(a, b)) in E8set for a, b in distant)
case += 1; d1, d2 = pair_case(local, Fr(1, 4)); PLANTED.append(show(case, "shared fair iid, local pairs", d1, d2, [Fr(0)] * 3, ".002"))
case += 1; d1, d2 = pair_case(distant, Fr(1, 4)); PLANTED.append(show(case, "shared fair iid, distant pairs", d1, d2, [Fr(0)] * 3, ".002"))
case += 1; d1, d2 = pair_case(local, Fr(-1, 4)); PLANTED.append(show(case, "complementary fair iid, local pairs", d1, d2, [Fr(0)] * 3, ".002"))
line("local pairs that are Moore edges: %d of 32;  distant pairs that are Moore edges: %d of 32" % (n_local_edges, n_dist_edges))
line("shared Markov L16 exact: p=1/4 -> %s = %.11g ; p=1/2 -> %s = %.11g" % (
    PLANTED[8][5][2], float(PLANTED[8][5][2]), PLANTED[9][5][2], float(PLANTED[9][5][2])))

# ----------------------------------------------------------------------------- A.4 fixtures
LAGS = (1, 4, 16)


def score(Xa, Xb, E):
    """Explicit direct sums on two integer histories of shape (T, N). Exact: integers, then Fractions."""
    T, N = len(Xa), len(Xa[0])
    D = [[Xa[t][i] - Xb[t][i] for i in range(N)] for t in range(T)]
    S1 = sum(D[t][i] * D[t][j] for t in range(T) for (i, j) in E)
    S2 = sum(sum(D[t]) ** 2 - sum(d * d for d in D[t]) for t in range(T))
    Pall = sum(D[t][i] * D[t][j] for t in range(T) for i in range(N) for j in range(i + 1, N))
    res = {"T": T, "N": N, "S1": S1, "S2": S2, "Pall": Pall,
           "D1": Fr(S1, 2 * T * len(E)), "D2": Fr(S2, 2 * T), "D2a": Fr(S2, 2 * T * N * (N - 1))}
    for l in LAGS:
        if T > l:
            SL = sum(D[t][i] * D[t + l][j] + D[t][j] * D[t + l][i] for t in range(T - l) for (i, j) in E)
            res["SL%d" % l] = SL; res["L%d" % l] = Fr(SL, 4 * len(E) * (T - l))
        else:
            res["SL%d" % l] = None; res["L%d" % l] = None
    res["D3"] = None if any(res["L%d" % l] is None for l in LAGS) else sum((res["L%d" % l] for l in LAGS), Fr(0)) / 3
    res["identity_S2_eq_2Pall"] = (S2 == 2 * Pall)
    res["nonedge_sum"] = Pall - S1
    return res


def grid_hist(fa, fb, T=64, L=8):
    Xa = [[fa(t, r, c) for r in range(L) for c in range(L)] for t in range(T)]
    Xb = [[fb(t, r, c) for r in range(L) for c in range(L)] for t in range(T)]
    return Xa, Xb


def report(name, res):
    g = lambda z: "unavailable" if z is None else "%s = %.15g" % (z, float(z))
    line("  %s  (T = %d, N = %d)" % (name, res["T"], res["N"]))
    line("    integer sums: S1 = %s, S2 = %s, SL1 = %s, SL4 = %s, SL16 = %s, all-pairs = %s, non-edge = %s" % (
        res["S1"], res["S2"], res["SL1"], res["SL4"], res["SL16"], res["Pall"], res["nonedge_sum"]))
    for k in ("D1", "D2", "D2a", "L1", "L4", "L16", "D3"):
        line("    %-3s = %s" % (k, g(res[k])))
    line("    finite-record identity S2 == 2 * all-pairs sum: %s ;  D2 - 2|E|D1 = %s" % (
        res["identity_S2_eq_2Pall"], Fr(res["S2"], 2 * res["T"]) - 2 * len(E8) * res["D1"]))


line("\n[A.4] deterministic fixtures, exact (t = 0..T-1, row r, column c, cell index 8r + c)")
report("F1 both replicas all zero", score(*grid_hist(lambda t, r, c: 0, lambda t, r, c: 0), E8))
report("F2 both replicas all one", score(*grid_hist(lambda t, r, c: 1, lambda t, r, c: 1), E8))
fa = lambda t, r, c: 1 if (t + 3 * r + 5 * c) % 7 < 3 else 0
fb = lambda t, r, c: 1 if (2 * t + r + 4 * c) % 11 < 5 else 0
report("F3 retained pair, mod 7 / mod 11", score(*grid_hist(fa, fb), E8))
p3 = lambda t, r, c: 1 if t % 3 in (0, 1) else 0
report("F4 period three, complementary", score(*grid_hist(p3, lambda t, r, c: 1 - p3(t, r, c)), E8))
report("F5 length 16 (F3's first 16 ticks)", score(*grid_hist(fa, fb, T=16), E8))

# ----------------------------------------------------------------------------- A.5 budgets, sizes, keys
line("\n[A.5] budgets, sizes and keys")
T_OBS, ADV, BURN = 4096, 5120, 1024
assert ADV - BURN == T_OBS
n_q = 13 * 24 * 2; n_c = 2 * 2 * 9 * 4; n_e = 2 * 3 * 24 * 2
line("qualification histories 13*24*2 = %d ; calibration trajectories 2*2*9*4 = %d ; evaluation trajectories 2*3*24*2 = %d" % (n_q, n_c, n_e))
line("lattice advances (calibration + evaluation) = %d ; full-grid uniforms per lattice stream = %d" % ((n_c + n_e) * ADV, ADV + 1))
line("bit-packed bytes: one 8x8 history of 4096 states = %d ; one 32x32 retained segment = %d" % (T_OBS * 64 // 8, T_OBS * 1024 // 8))
line("  qualification total = %d bytes ; evaluation total = %d bytes ; calibration if histories were kept = %d bytes" % (
    n_q * T_OBS * 64 // 8, n_e * T_OBS * 1024 // 8, n_c * T_OBS * 1024 // 8))
cell_ticks = 4 * T_OBS * 1024
line("calibration: cell-ticks per candidate = %d ; exact target totals: p=.25 -> %s ; p=.5 -> %s" % (
    cell_ticks, Fr(1, 4) * cell_ticks, Fr(1, 2) * cell_ticks))
line("evaluation: cell-ticks per replica pair = %d" % (2 * T_OBS * 1024))
keys = set()
for cs in range(1, 14):
    for rep in range(24):
        for cp in (0, 1): keys.add((10, 20261208, 1, cs, 0, 0, 0, rep, cp))
for tg in (0, 1):
    for gn in (1, 2):
        for j in range(9):
            for rep in range(4): keys.add((10, 20261208, 2, 0, tg, gn, j, rep, 0))
for tg in (0, 1):
    for gn in (0, 1, 2):
        for rep in range(24):
            for cp in (0, 1): keys.add((10, 20261208, 3, 0, tg, gn, 0, rep, cp))
for cs in (0, 1): keys.add((10, 20261208, 4, cs, 0, 0, 0, 0, 0))
line("distinct key tuples of phases 1-4 (enumerated as tuples only; none instantiated): %d = %d + %d + %d + 2" % (len(keys), n_q, n_c, n_e))
line("accumulator bounds, 32x32, T = 4096: |S2| <= %d ; |SL| <= %d ; both far inside int64" % (T_OBS * 1024 * 1024, 2 * 4096 * T_OBS))

# ----------------------------------------------------------------------------- A.6 carried forecasts
line("\n[A.6] forecasts carried by reference from Part A draft 2 (calculations; no rule reads them)")


def closure_p(eta, g):
    """Root in (0, ceiling) of q*p = (1-p)*(1 - exp(-(eta + g*p))): homogeneous stationary mean-density closure."""
    f = lambda p: (1 - p) * (1 - math.exp(-(eta + g * p))) - q * p
    lo, hi = 1e-12, ceiling
    if f(lo) <= 0: return 0.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f(mid) > 0: lo = mid
        else: hi = mid
    return 0.5 * (lo + hi)


for p in TARGETS:
    for g in (0.1, 0.2):
        occ = [closure_p(j * eta_ind(p) / 8, g) for j in range(9)]
        best = min(range(9), key=lambda j: (abs(occ[j] - p), j))
        hp = q / ((1 - p) * (1 - (1 + q) * p))
        share = (best * eta_ind(p) / 8) / (best * eta_ind(p) / 8 + g * occ[best])
        line("target %.2f gain %.1f : closure best j = %d, floor %.8f, occupancy %.8f, error %+.8f ; dp/deta = %.5f, step %.5f ; mean-hazard floor share %.4f" % (
            p, g, best, best * eta_ind(p) / 8, occ[best], occ[best] - p, 1 / (hp - g), (eta_ind(p) / 8) / (hp - g), share))
for p in TARGETS:
    a = q * p / (1 - p); R = 1 - a - q
    coef = 2 * R * (1 - a) * (1 - p) * p * (1 - p) / (8 * (1 - R * R))
    line("first-order D1 coefficient at p = %.2f : %.5f per unit gain ; per 0.1 gain %.5f (declared resolution .001)" % (p, coef, 0.1 * coef))
r = 0.8; T = T_OBS
for p in TARGETS:
    v = p * (1 - p)
    gam = lambda h: v * (1 - 2 * p) ** 2 / 2 * r ** h + v * v * r ** (2 * h)
    var = (T * gam(0) + 2 * sum((T - h) * gam(h) for h in range(1, T))) / T ** 2
    line("shared Markov p = %.2f : one-pair Var(D1) = %.7e ; half-width t(23,.975)*sqrt(Var/24) = %.6f" % (
        p, var, CRIT["ordinary 95%   t(23, .975)"] * math.sqrt(var / 24)))
line("\nend")
