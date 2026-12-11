"""L2's round-1 counterexamples D1 and D2, run on the repaired M1. Deterministic arrays; no stream, no random number, no lattice.

Usage: python3 f10_m1_r2_l2_scenarios.py /path/to/extracted/packet
The inputs are those of L2's Appendix A (round 1). Each operation is reported with what it now does.
"""
import json
import sys
from pathlib import Path

import numpy as np

root = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(root / "flights/mfa_fidelity/instrument"))
sys.dont_write_bytecode = True
from mfa_instrument.f10 import measures as M
from mfa_instrument.f10 import recorder as R


def outcome(fn, *args):
    try:
        fn(*args)
    except Exception as exc:
        return {"refused_with": type(exc).__name__, "message": str(exc)}
    return {"refused_with": None}


data = np.ones((17, 8, 8), dtype=np.bool_)
mask = np.zeros_like(data)
mask[:, 0, 0] = True
masked = np.ma.array(data, mask=mask)
zero = np.zeros_like(data)
rec = R.Recorder(8, 8, 17, retain=(0, 16))
d1 = {
    "score_pair": outcome(M.score_pair, masked, zero),
    "direct_sum_score": outcome(M.direct_sum_score, masked, zero),
    "record_history": outcome(R.record_history, masked),
    "pack_states": outcome(R.pack_states, masked),
    "observe": outcome(rec.observe, masked[0]),
    "recorder_unchanged_after_refusal": rec.observed == 0 and rec.packed() == b"",
    "plain_arrays_still_scored_D1": M.score_pair(data, zero).value("D1"),
}
print("D1", json.dumps(d1, sort_keys=True))

original_unpack = R.unpack_states


def corrupt_unpack(*args, **kwargs):
    result = original_unpack(*args, **kwargs)
    if result.shape[1:] == (7, 8):
        result = result.astype(np.float64)
        result.flat[0] = np.nan
    return result


R.unpack_states = corrupt_unpack
try:
    d2 = {"run_fixtures_with_a_nonfinite_F6_readback": outcome(R.run_fixtures),
          "F1_to_F5_pass_under_the_same_fault": [R.run_fixture(n).passed for n in ("F1", "F2", "F3", "F4", "F5")]}
finally:
    R.unpack_states = original_unpack
f6 = R.run_fixture("F6")
d2["ordinary_F6"] = {"passed": f6.passed, "outcome": f6.outcome, "detail": f6.detail}
print("D2", json.dumps(d2, sort_keys=True))
assert not any(name.startswith("mfa_instrument.") and not name.startswith("mfa_instrument.f10") for name in sys.modules)
