"""Reproduce review findings on the unchanged F10 M1 round-1 packet.

Usage: python3 l2_m1_counterexamples.py /path/to/extracted/packet
No stream is created, no random number is drawn, and no lattice is advanced.
"""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np


root = Path(sys.argv[1]).resolve()
instrument = root / "flights/mfa_fidelity/instrument"
expected = {
    "config.py": "0cffebc52d7115a169bc25b1ecd16b55c2ba1730f19bcc18fe3bd62af9629b0b",
    "measures.py": "79ba280733a9d5e099edf6e9cdecc695a425534afda228d8bd31c1af8518a02e",
    "recorder.py": "fe931667c8beb962249857a5f6eb378b1aa9bfba09615f75acb072e7e484729b",
}
for name, digest in expected.items():
    assert hashlib.sha256((instrument / "mfa_instrument/f10" / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(instrument))
sys.dont_write_bytecode = True
from mfa_instrument.f10 import config as C
from mfa_instrument.f10 import measures as M
from mfa_instrument.f10 import recorder as R


# D1: a missing cell at every observation time must not be silently omitted
# or turned into its hidden underlying data. These are deterministic arrays.
data = np.ones((17, 8, 8), dtype=np.bool_)
mask = np.zeros_like(data)
mask[:, 0, 0] = True
masked = np.ma.array(data, mask=mask)
zero = np.zeros_like(data)
plain = M.score_pair(data, zero)
scored = M.score_pair(masked, zero)
recorded = R.record_history(masked)
through = R.score_recorded(recorded, R.record_history(zero))
direct_error = None
try:
    M.direct_sum_score(masked, zero)
except Exception as exc:
    direct_error = {"type": type(exc).__name__, "message": str(exc)}
assert plain.value("D1") == 0.5 and plain.value("D2") == 2016.0
assert scored.value("D1") == 0.484375 and scored.value("D2") == 1953.0
assert not scored.unavailable
assert through.value("D1") == 0.5
assert np.all(recorded.counts() == 64)
print("D1", json.dumps({
    "unmasked_scores": dict(plain.scores),
    "masked_scores": dict(scored.scores),
    "masked_unavailable": dict(scored.unavailable),
    "through_recorder_D1": through.value("D1"),
    "recorded_first_count": int(recorded.counts()[0]),
    "pack_states_accepts_masked_bytes": len(R.pack_states(masked)),
    "direct_scorer_error": direct_error,
}, sort_keys=True))


# D2: simulate a corrupt unpacker result, keeping the actual M1 scorer and
# F6 histories unchanged. Its nonfinite-input error is an apparatus failure,
# not F6's expected shape-mismatch refusal. Restore the function afterwards.
original_unpack = R.unpack_states


def corrupt_unpack(*args, **kwargs):
    result = original_unpack(*args, **kwargs)
    # The error is confined to F6's 7x8 replica. F1-F5 remain unchanged.
    if result.shape[1:] == (7, 8):
        result = result.astype(np.float64)
        result.flat[0] = np.nan
    return result


R.unpack_states = corrupt_unpack
try:
    fixtures = R.run_fixtures()
    fixture = fixtures[-1]
finally:
    R.unpack_states = original_unpack
assert all(item.passed for item in fixtures)
assert fixture.passed is True
assert fixture.outcome == "refused as prescribed"
assert "nonfinite" in fixture.detail
print("D2", json.dumps({
    "passed": fixture.passed, "outcome": fixture.outcome, "detail": fixture.detail,
    "all_fixture_pass_flags": [item.passed for item in fixtures],
}, sort_keys=True))


# D3: inspect the actual canonical data, not comments in config.py.
spec = C.specification()
settings = spec.as_dict()["settings"]
identities = C.verify_frozen_identity()
assert spec.sha256 == "5d39daafd81172fca47700edcf4f6216afe46831ac0b771571708a20765648de"
print("D3", json.dumps({
    "specification_bytes": len(spec.canonical),
    "verified_identities": identities,
    "estimator": settings["estimator"],
    "lattice": settings["lattice"],
    "calibration": settings["calibration"],
    "primary": settings["primary"],
    "pre_run_boundary": settings["streams"]["pre_run_boundary"],
}, sort_keys=True))

assert not any(name.startswith("mfa_instrument.") and not name.startswith("mfa_instrument.f10") for name in sys.modules)
for name, digest in expected.items():
    assert hashlib.sha256((instrument / "mfa_instrument/f10" / name).read_bytes()).hexdigest() == digest
