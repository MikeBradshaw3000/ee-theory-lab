"""mfa_instrument.f10.measures — the two-replica estimators of Contract F10 v0.2 §§2–3.

One replica pair is two complete histories Xa, Xb of shape (T, rows, cols). With the signed difference
Δ_i(t) = Xa_i(t) − Xb_i(t), formed in signed integers, the instrument accumulates the exact integers

    acc_D1 = Σ_t Σ_E Δ_i(t)·Δ_j(t)                                      D1  = acc_D1 / (2·T·|E|)
    acc_D2 = Σ_t [ (Σ_i Δ_i(t))² − Σ_i Δ_i(t)² ]                        D2  = acc_D2 / (2·T)
    acc_Lℓ = Σ_{t=1}^{T−ℓ} Σ_E [ Δ_i(t)·Δ_j(t+ℓ) + Δ_j(t)·Δ_i(t+ℓ) ]    L_ℓ = acc_Lℓ / (4·|E|·(T − ℓ)),  ℓ = 1, 4, 16

and D2a = acc_D2 / (2·T·N·(N − 1)), D3 = (L_1 + L_4 + L_16)/3 in float64 in that order (§3.3). E holds
each unordered pair of distinct Moore neighbours once, with periodic boundaries (§2).

Two scorers are here. `score_pair` is the instrument's: array arithmetic over the edge list.
`direct_sum_score` is the explicit one: loops over ticks, cells and pairs in Python integers, with its
own enumeration of neighbours and with acc_D2 taken as twice the sum over all unordered pairs. The
fixtures compare them (§4.5).

Unavailable, by component (§3.5, reading R2): D1 needs T ≥ 1 and a non-empty E; D2 and D2a need T ≥ 1
and N ≥ 2; L_ℓ needs T > ℓ and a non-empty E; D3 needs all three components. Nonfinite or malformed
input is invalid and is refused with `F10InvalidInput`. A history is a plain `numpy.ndarray`: a masked
array, or any other subclass, is refused before any arithmetic, so a missing observation is never scored
and never silently omitted. Two valid replicas of different shapes are refused with the subtype
`F10ShapeMismatch`, which is the prescribed refusal of fixture F6. No empirical variance is in any denominator, and
a per-pair score is not checked against the range of a population covariance.

Nothing in this file draws a random number or advances a lattice.
"""
from __future__ import annotations

import dataclasses
import types
from typing import Dict, List, Mapping, Optional, Tuple

import numpy as np

from . import config as C

_LAG_ACC = tuple(("acc_L%d" % lag, "L_%d" % lag, lag) for lag in C.F10_LAGS)


class F10InvalidInput(ValueError):
    """Nonfinite or malformed input: invalid, refused (contract §3.5)."""


class F10ShapeMismatch(F10InvalidInput):
    """Two replicas, each valid by itself, whose shapes differ. Fixture F6's prescribed refusal (§4.5) is this and nothing else."""

    def __init__(self, shape_a, shape_b):
        self.shape_a, self.shape_b = tuple(int(x) for x in shape_a), tuple(int(x) for x in shape_b)
        super().__init__("the two replicas have different shapes: %s and %s" % (self.shape_a, self.shape_b))


@dataclasses.dataclass(frozen=True)
class PairScore:
    """The record of one replica pair: its integer accumulators and its seven scores. None marks an unavailable value."""

    ticks: int
    rows: int
    cols: int
    n_cells: int
    n_edges: int
    accumulators: Mapping[str, Optional[int]]
    scores: Mapping[str, Optional[float]]
    unavailable: Mapping[str, str]

    def value(self, name: str) -> Optional[float]:
        return self.scores[name]


def _check_grid(rows, cols) -> Tuple[int, int]:
    for x in (rows, cols):
        if isinstance(x, (bool, np.bool_)) or not isinstance(x, (int, np.integer)) or x < 1:
            raise F10InvalidInput("a grid has at least one row and one column")
    return int(rows), int(cols)


def edge_pairs(rows: int, cols: int) -> np.ndarray:
    """E for a periodic rows×cols grid: each unordered pair of distinct Moore neighbours once, as (i, j) with i < j.

    Cell (m, n) has index m·cols + n. On a grid with at least three rows and three columns |E| = 4N. On a
    smaller grid the wrap makes some neighbours coincide; a pair is still held once and no cell is paired with itself.
    """
    rows, cols = _check_grid(rows, cols)
    pairs = set()
    for m in range(rows):
        for n in range(cols):
            i = m * cols + n
            for dm, dn in ((0, 1), (1, -1), (1, 0), (1, 1)):          # one of each opposite pair of the eight offsets
                j = ((m + dm) % rows) * cols + (n + dn) % cols
                if i != j:
                    pairs.add((i, j) if i < j else (j, i))
    return np.array(sorted(pairs), dtype=np.int64).reshape(-1, 2)


def _history(x, name: str) -> np.ndarray:
    if type(x) is not np.ndarray:                                     # a subclass can change arithmetic: a masked array skips cells
        if isinstance(x, np.ma.MaskedArray):
            raise F10InvalidInput("%s is a masked array; a missing observation is neither scored nor omitted" % name)
        raise F10InvalidInput("%s is not a plain numpy array" % name)
    if x.ndim != 3:
        raise F10InvalidInput("%s is not a history of shape (T, rows, cols)" % name)
    if x.shape[1] < 1 or x.shape[2] < 1:
        raise F10InvalidInput("%s has an empty grid" % name)
    if x.dtype == np.bool_:
        return x
    if np.issubdtype(x.dtype, np.floating):
        if not np.all(np.isfinite(x)):
            raise F10InvalidInput("%s holds a nonfinite value" % name)
        raise F10InvalidInput("%s is a float array; a state is Boolean" % name)
    if not np.issubdtype(x.dtype, np.integer):
        raise F10InvalidInput("%s is not a Boolean or integer array" % name)
    if x.size and (x.min() < 0 or x.max() > 1):
        raise F10InvalidInput("%s holds a value other than 0 and 1" % name)
    return x


def signed_difference(xa, xb) -> np.ndarray:
    """Δ = Xa − Xb as an int8 array of shape (T, N), after validation. Never a Boolean subtraction."""
    xa, xb = _history(xa, "replica a"), _history(xb, "replica b")
    if xa.shape != xb.shape:
        raise F10ShapeMismatch(xa.shape, xb.shape)
    t, n = xa.shape[0], xa.shape[1] * xa.shape[2]
    return xa.astype(np.int8).reshape(t, n) - xb.astype(np.int8).reshape(t, n)


def _availability(ticks: int, n_cells: int, n_edges: int) -> Dict[str, str]:
    """Reading R2: the cause for each unavailable value; a value absent from the result is available."""
    out: Dict[str, str] = {}
    no_t = "no retained state" if ticks < 1 else ""
    no_e = "empty edge set" if n_edges < 1 else ""
    if no_t or no_e:
        out["D1"] = no_t or no_e
    if no_t or n_cells < 2:
        out["D2"] = out["D2a"] = no_t or "fewer than two cells"
    for _, name, lag in _LAG_ACC:
        if ticks <= lag or no_e:
            out[name] = no_e or ("T = %d is not above the lag %d" % (ticks, lag))
    missing = [name for _, name, _ in _LAG_ACC if name in out]
    if missing:
        out["D3"] = "needs all three lag components; unavailable: " + ", ".join(missing)
    return out


def _pair_score(acc: Dict[str, Optional[int]], ticks: int, rows: int, cols: int, n_edges: int) -> PairScore:
    """Scores from the integer accumulators. Each is one float64 division of an integer by an integer (§3.3); D3 is the exception."""
    n = rows * cols
    unavailable = _availability(ticks, n, n_edges)
    scores: Dict[str, Optional[float]] = {name: None for name in C.F10_SCORE_NAMES}
    if "D1" not in unavailable:
        scores["D1"] = int(acc["acc_D1"]) / (2 * ticks * n_edges)
    if "D2" not in unavailable:
        scores["D2"] = int(acc["acc_D2"]) / (2 * ticks)
        scores["D2a"] = int(acc["acc_D2"]) / (2 * ticks * n * (n - 1))
    for acc_name, name, lag in _LAG_ACC:
        if name not in unavailable:
            scores[name] = int(acc[acc_name]) / (4 * n_edges * (ticks - lag))
    if "D3" not in unavailable:
        scores["D3"] = ((scores["L_1"] + scores["L_4"]) + scores["L_16"]) / 3.0
    accumulators = {name: (None if acc.get(name) is None else int(acc[name])) for name in C.F10_ACCUMULATOR_NAMES}
    return PairScore(ticks=ticks, rows=rows, cols=cols, n_cells=n, n_edges=n_edges,
                     accumulators=types.MappingProxyType(accumulators), scores=types.MappingProxyType(scores),
                     unavailable=types.MappingProxyType(dict(unavailable)))


def score_pair(xa, xb) -> PairScore:
    """The instrument's scorer: the integer accumulators of one replica pair by array arithmetic, and its seven scores."""
    d = signed_difference(xa, xb)
    ticks, rows, cols = int(xa.shape[0]), int(xa.shape[1]), int(xa.shape[2])
    edges = edge_pairs(rows, cols)
    n_edges = int(edges.shape[0])
    unavailable = _availability(ticks, rows * cols, n_edges)
    acc: Dict[str, Optional[int]] = {name: None for name in C.F10_ACCUMULATOR_NAMES}
    if n_edges:
        ei, ej = edges[:, 0], edges[:, 1]
        di, dj = d[:, ei], d[:, ej]                                   # int8; a product of two of {-1, 0, 1} stays in int8
        if "D1" not in unavailable:
            acc["acc_D1"] = int((di * dj).sum(dtype=np.int64))
        for acc_name, name, lag in _LAG_ACC:
            if name not in unavailable:
                acc[acc_name] = int((di[:ticks - lag] * dj[lag:]).sum(dtype=np.int64)) + int((dj[:ticks - lag] * di[lag:]).sum(dtype=np.int64))
    if "D2" not in unavailable:
        total = d.sum(axis=1, dtype=np.int64)
        squares = (d * d).sum(axis=1, dtype=np.int64)
        acc["acc_D2"] = int((total * total - squares).sum(dtype=np.int64))
    return _pair_score(acc, ticks, rows, cols, n_edges)


def _direct_neighbour_pairs(rows: int, cols: int) -> List[Tuple[int, int]]:
    """The explicit scorer's own E: every cell against its eight offsets, unordered pairs collected as sets."""
    seen = set()
    for m in range(rows):
        for n in range(cols):
            for dm in (-1, 0, 1):
                for dn in (-1, 0, 1):
                    if dm == 0 and dn == 0:
                        continue
                    a, b = (m, n), ((m + dm) % rows, (n + dn) % cols)
                    if a != b:
                        seen.add(frozenset((a, b)))
    out = []
    for pair in seen:
        (m1, n1), (m2, n2) = sorted(pair)
        out.append((m1 * cols + n1, m2 * cols + n2))
    return sorted(out)


def direct_sums(xa, xb) -> Dict[str, object]:
    """Explicit sums in Python integers. acc_D2 is twice the sum over all unordered pairs of cells, not the square formula."""
    signed_difference(xa, xb)                                         # validation only; the sums below read the histories themselves
    ticks, rows, cols = int(xa.shape[0]), int(xa.shape[1]), int(xa.shape[2])
    n = rows * cols
    delta = [[int(xa[t, m, k]) - int(xb[t, m, k]) for m in range(rows) for k in range(cols)] for t in range(ticks)]
    pairs = _direct_neighbour_pairs(rows, cols)
    unavailable = _availability(ticks, n, len(pairs))
    acc: Dict[str, Optional[int]] = {name: None for name in C.F10_ACCUMULATOR_NAMES}
    if "D1" not in unavailable:
        acc["acc_D1"] = sum(row[i] * row[j] for row in delta for i, j in pairs)
    all_pairs: Optional[int] = None
    if "D2" not in unavailable:
        all_pairs = sum(row[i] * row[j] for row in delta for i in range(n) for j in range(i + 1, n))
        acc["acc_D2"] = 2 * all_pairs
    for acc_name, name, lag in _LAG_ACC:
        if name not in unavailable:
            acc[acc_name] = sum(delta[t][i] * delta[t + lag][j] + delta[t][j] * delta[t + lag][i] for t in range(ticks - lag) for i, j in pairs)
    return {"accumulators": acc, "all_pairs_sum": all_pairs, "ticks": ticks, "rows": rows, "cols": cols, "n_edges": len(pairs)}


def direct_sum_score(xa, xb) -> PairScore:
    """The explicit direct-sum scorer (§4.5, §9)."""
    s = direct_sums(xa, xb)
    return _pair_score(s["accumulators"], s["ticks"], s["rows"], s["cols"], s["n_edges"])


# ---------------------------------------------------------------------------------------------------
# The histories of the deterministic fixtures (§4.5): 8×8, t = 0..T−1, cell (m, n)
# ---------------------------------------------------------------------------------------------------
FIXTURE_NAMES: Tuple[str, ...] = tuple(name for name, _, _, _ in C.F10_FIXTURES)
_FIXTURE_TICKS: Dict[str, int] = {name: ticks for name, ticks, _, _ in C.F10_FIXTURES}


def _f3(ticks: int) -> Tuple[np.ndarray, np.ndarray]:
    g = C.F10_QUAL_GRID
    xa = np.zeros((ticks, g, g), dtype=np.bool_)
    xb = np.zeros((ticks, g, g), dtype=np.bool_)
    for t in range(ticks):
        for m in range(g):
            for n in range(g):
                xa[t, m, n] = (t + 3 * m + 5 * n) % 7 < 3
                xb[t, m, n] = (2 * t + m + 4 * n) % 11 < 5
    return xa, xb


def fixture_histories(name: str) -> Tuple[np.ndarray, np.ndarray]:
    """The two replicas of one fixture, as Boolean arrays (T, rows, cols). F6's replicas have different shapes by declaration."""
    if name not in _FIXTURE_TICKS:
        raise F10InvalidInput("no fixture is named %r" % (name,))
    g, ticks = C.F10_QUAL_GRID, _FIXTURE_TICKS[name]
    if name == "F1":
        return np.zeros((ticks, g, g), dtype=np.bool_), np.zeros((ticks, g, g), dtype=np.bool_)
    if name == "F2":
        return np.ones((ticks, g, g), dtype=np.bool_), np.ones((ticks, g, g), dtype=np.bool_)
    if name == "F3":
        return _f3(ticks)
    if name == "F4":
        xa = np.zeros((ticks, g, g), dtype=np.bool_)
        for t in range(ticks):
            xa[t, :, :] = t % 3 in (0, 1)
        return xa, np.logical_not(xa)
    if name == "F5":
        xa, xb = _f3(_FIXTURE_TICKS["F3"])
        return xa[:ticks].copy(), xb[:ticks].copy()
    return np.zeros((ticks, g - 1, g), dtype=np.bool_), np.zeros((ticks, g, g), dtype=np.bool_)      # F6: shapes 7×8 and 8×8
