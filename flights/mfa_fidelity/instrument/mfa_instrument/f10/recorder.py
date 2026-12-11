"""mfa_instrument.f10.recorder — the recorder of Contract F10 v0.2, and the harness of fixtures F1 to F6 (§4.5).

A `Recorder` watches one history. It is given each instantaneous state in order, tick 0 first. It keeps
the count of active cells at every tick it is given, and it keeps its own copy of the states of the
retained ticks. The retained states are bit-packed for the record: ticks in order, cells in row-major
order within a tick, most significant bit first, zero bits to the end of the last byte (§8.2, §11.1).

Recording consumes no dynamics randomness and cannot write to live states (§9): a recorder holds no
generator, and it only reads the array it is given and copies from it. It never keeps a reference to it.
A state or history is a plain Boolean `numpy.ndarray`. A masked array, or any other subclass, is refused
before anything is counted, copied or packed, and a refused state leaves the recorder as it was.

`score_recorded` scores a replica pair from the two recorders' packed records, so a score obtained
"through the recorder" has passed through the stored form.

The fixture harness returns, for each fixture, whether its prescribed outcome was returned. F5's
unavailable values and F6's refusal are prescribed outcomes: returning them is a pass (§4.5, §10.4).
F6's refusal is one thing only: `F10ShapeMismatch` for the declared shapes, raised by the scorer after each
replica has passed validation. Any other exception, another invalid-input error included, is not caught here.

Nothing in this file draws a random number or advances a lattice.
"""
from __future__ import annotations

import dataclasses
import hashlib
from typing import Optional, Tuple

import numpy as np

from . import config as C
from . import measures as M


class F10RecorderError(ValueError):
    """A recorder was given something it does not record, or was asked for something it does not hold."""


def _plain_boolean(x, ndim: int) -> bool:
    """True for a plain numpy.ndarray of Boolean dtype with ndim dimensions. A subclass, a masked array included, is not one."""
    return type(x) is np.ndarray and x.dtype == np.bool_ and x.ndim == ndim


def _positive_int(x, what: str) -> int:
    if isinstance(x, (bool, np.bool_)) or not isinstance(x, (int, np.integer)) or x < 1:
        raise F10RecorderError("%s is a positive integer" % what)
    return int(x)


def pack_states(states: np.ndarray) -> bytes:
    """Bit-pack Boolean states of shape (T, rows, cols): tick, then row, then column; most significant bit first; zero-padded."""
    if not _plain_boolean(states, 3):
        raise F10RecorderError("states to pack are a plain Boolean array of shape (T, rows, cols); a masked array or other subclass is refused")
    return np.packbits(states.reshape(-1), bitorder="big").tobytes()


def unpack_states(packed: bytes, ticks: int, rows: int, cols: int) -> np.ndarray:
    """The inverse of `pack_states`. Refuses a byte string of the wrong length or with a nonzero padding bit."""
    if isinstance(ticks, (bool, np.bool_)) or not isinstance(ticks, (int, np.integer)) or ticks < 0:
        raise F10RecorderError("the number of ticks is a non-negative integer")
    rows, cols = _positive_int(rows, "the number of rows"), _positive_int(cols, "the number of columns")
    n_bits = int(ticks) * rows * cols
    if not isinstance(packed, (bytes, bytearray)) or len(packed) != (n_bits + 7) // 8:
        raise F10RecorderError("the packed record does not have the length its shape requires")
    bits = np.unpackbits(np.frombuffer(bytes(packed), dtype=np.uint8), bitorder="big")
    if bits[n_bits:].any():
        raise F10RecorderError("a padding bit of the packed record is not zero")
    return bits[:n_bits].astype(np.bool_).reshape(int(ticks), rows, cols)


class Recorder:
    """Watches one history of `n_states` instantaneous states, ticks 0 to n_states − 1.

    retain = (first, last): the inclusive ticks whose states are kept. retain = None keeps counts only.
    """

    def __init__(self, rows: int, cols: int, n_states: int, retain: Optional[Tuple[int, int]] = None):
        self._rows, self._cols = _positive_int(rows, "the number of rows"), _positive_int(cols, "the number of columns")
        self._n_states = _positive_int(n_states, "the number of states")
        if retain is None:
            self._first, self._last = 0, -1
        else:
            if (not isinstance(retain, tuple) or len(retain) != 2
                    or any(isinstance(x, (bool, np.bool_)) or not isinstance(x, (int, np.integer)) for x in retain)
                    or not 0 <= retain[0] <= retain[1] < self._n_states):
                raise F10RecorderError("retain is (first, last) with 0 <= first <= last < n_states, or None")
            self._first, self._last = int(retain[0]), int(retain[1])
        self._counts = np.zeros(self._n_states, dtype=np.int64)
        self._kept = np.zeros((self._last - self._first + 1, self._rows, self._cols), dtype=np.bool_)
        self._observed = 0

    @property
    def shape(self) -> Tuple[int, int]:
        return self._rows, self._cols

    @property
    def n_states(self) -> int:
        return self._n_states

    @property
    def observed(self) -> int:
        """States given so far."""
        return self._observed

    @property
    def complete(self) -> bool:
        return self._observed == self._n_states

    @property
    def retain(self) -> Optional[Tuple[int, int]]:
        return None if self._last < self._first else (self._first, self._last)

    def observe(self, state) -> None:
        """Record the next state. The array is read and copied from; it is not written to and no reference to it is kept."""
        if self._observed >= self._n_states:
            raise F10RecorderError("the recorder has already been given all %d states" % self._n_states)
        if not _plain_boolean(state, 2) or state.shape != (self._rows, self._cols):
            raise F10RecorderError("a state is a plain Boolean array of shape (%d, %d); a masked array or other subclass is refused" % (self._rows, self._cols))
        tick = self._observed
        self._counts[tick] = int(np.count_nonzero(state))
        if self._first <= tick <= self._last:
            np.copyto(self._kept[tick - self._first], state)
        self._observed = tick + 1

    def counts(self) -> np.ndarray:
        """Active cells at each tick given so far (a copy)."""
        return self._counts[:self._observed].copy()

    def active_total(self, first: int, last: int) -> int:
        """Active cell-ticks over the inclusive ticks first to last. Every tick asked for must have been given."""
        if any(isinstance(x, (bool, np.bool_)) or not isinstance(x, (int, np.integer)) for x in (first, last)) or not 0 <= first <= last < self._observed:
            raise F10RecorderError("active_total needs 0 <= first <= last, and every tick asked for already given")
        return int(self._counts[int(first):int(last) + 1].sum(dtype=np.int64))

    def retained_ticks(self) -> int:
        """How many of the retained ticks have been given so far."""
        return max(0, min(self._observed, self._last + 1) - self._first)

    def packed(self) -> bytes:
        """The bit-packed states of the retained ticks given so far."""
        return pack_states(self._kept[:self.retained_ticks()])

    def sha256(self) -> str:
        return hashlib.sha256(self.packed()).hexdigest()

    def retained_states(self) -> np.ndarray:
        """The retained states given so far, read back from the packed record."""
        return unpack_states(self.packed(), self.retained_ticks(), self._rows, self._cols)


def record_history(history: np.ndarray) -> Recorder:
    """Pass a whole Boolean history (T, rows, cols) through a recorder that retains every tick."""
    if not _plain_boolean(history, 3) or history.shape[0] < 1:
        raise F10RecorderError("a history to record is a plain Boolean array (T, rows, cols) with T >= 1; a masked array or other subclass is refused")
    rec = Recorder(history.shape[1], history.shape[2], history.shape[0], retain=(0, history.shape[0] - 1))
    for t in range(history.shape[0]):
        rec.observe(history[t])
    return rec


def score_recorded(rec_a: Recorder, rec_b: Recorder) -> M.PairScore:
    """Score a replica pair from the two recorders' packed records. Both must be complete and must have watched and retained the same ticks."""
    for rec in (rec_a, rec_b):
        if not isinstance(rec, Recorder) or not rec.complete or rec.retain is None:
            raise F10RecorderError("scoring needs two complete recorders that retain states")
    if rec_a.n_states != rec_b.n_states or rec_a.retain != rec_b.retain:
        raise F10RecorderError("the two recorders of a pair watch the same number of states and retain the same ticks")
    return M.score_pair(rec_a.retained_states(), rec_b.retained_states())


# ---------------------------------------------------------------------------------------------------
# The fixture harness (§4.5; §10.3 job 1)
# ---------------------------------------------------------------------------------------------------
@dataclasses.dataclass(frozen=True)
class FixtureResult:
    """One fixture's outcome. `passed` is True when the fixture returned its prescribed outcome."""

    name: str
    passed: bool
    outcome: str
    detail: str
    recorded: Optional[M.PairScore]
    direct: Optional[M.PairScore]


def _through_recorder(name: str) -> M.PairScore:
    xa, xb = M.fixture_histories(name)
    return score_recorded(record_history(xa), record_history(xb))


def run_fixture(name: str) -> FixtureResult:
    """Run one fixture and compare what it returns with the 'Required' column of §4.5."""
    if name not in M.FIXTURE_NAMES:
        raise F10RecorderError("no fixture is named %r" % (name,))
    tol = C.F10_FIXTURE_TOL
    if name == "F6":
        xa, xb = M.fixture_histories(name)
        rec_a, rec_b = record_history(xa), record_history(xb)         # a failure here is not F6's refusal and is not caught
        g, ticks = C.F10_QUAL_GRID, dict((n, t) for n, t, _, _ in C.F10_FIXTURES)["F6"]
        try:
            score = score_recorded(rec_a, rec_b)
        except M.F10ShapeMismatch as refusal:                     # the prescribed cause only; any other invalid input propagates (§10.4)
            ok = (refusal.shape_a, refusal.shape_b) == ((ticks, g - 1, g), (ticks, g, g))
            return FixtureResult(name, ok, "refused as prescribed" if ok else "not as prescribed", str(refusal), None, None)
        return FixtureResult(name, False, "not as prescribed", "replicas of different shapes were scored", score, None)
    score = _through_recorder(name)
    if name in ("F1", "F2"):
        ok = not score.unavailable and all(score.scores[k] == 0.0 for k in C.F10_SCORE_NAMES)
        return FixtureResult(name, ok, "values" if ok else "not as prescribed", "all seven values exactly 0" if ok else "a value is not exactly 0", score, None)
    if name == "F3":
        xa, xb = M.fixture_histories(name)
        sums = M.direct_sums(xa, xb)
        direct = M.direct_sum_score(xa, xb)
        agree = (not score.unavailable and not direct.unavailable
                 and all(abs(score.scores[k] - direct.scores[k]) <= tol for k in C.F10_SCORE_NAMES))
        identity = sums["all_pairs_sum"] is not None and score.accumulators["acc_D2"] == 2 * sums["all_pairs_sum"]
        ok = agree and identity
        detail = "direct sums and the recorder agree within 1e-12; acc_D2 = %s = 2 x %s" % (score.accumulators["acc_D2"], sums["all_pairs_sum"])
        if not ok:
            detail = "agreement within 1e-12: %s; acc_D2 equal to twice the all-pairs sum: %s" % (agree, identity)
        return FixtureResult(name, ok, "values" if ok else "not as prescribed", detail, score, direct)
    if name == "F4":
        names = ("L_1", "L_4", "L_16", "D3")
        ok = all(score.scores[k] is not None and abs(score.scores[k] - (-1.0 / 6.0)) <= tol for k in names)
        return FixtureResult(name, ok, "values" if ok else "not as prescribed",
                             "L_1 = L_4 = L_16 = D3 = -1/6 within 1e-12" if ok else "a lag value is not -1/6 within 1e-12", score, None)
    # F5
    ok = (set(score.unavailable) == {"L_16", "D3"} and score.scores["L_16"] is None and score.scores["D3"] is None
          and all(isinstance(score.scores[k], float) and np.isfinite(score.scores[k]) for k in ("D1", "D2", "D2a", "L_1", "L_4")))
    return FixtureResult(name, ok, "unavailable as prescribed" if ok else "not as prescribed",
                         "L_16 and D3 unavailable; the other five values returned" if ok else "the unavailable values are not exactly L_16 and D3", score, None)


def run_fixtures() -> Tuple[FixtureResult, ...]:
    """F1 to F6 in order."""
    return tuple(run_fixture(name) for name in M.FIXTURE_NAMES)
