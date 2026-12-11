"""Tests of Flight 10 module M1 (Contract F10 v0.2 §9): config, streams, measures, recorder.

Inside the contract's §6.4 boundary. No lattice is advanced and nothing of e1, f8 or f9 is imported.
Every generator in this file is built from a phase 0 key. Keys of phases 1 to 4 appear only as tuples:
they are counted and checked, and every attempt to build a generator from one is a refusal that the
test asserts. Expected values are typed here from the contract (§4.1, §6.1, Appendix A) and are not
taken from the module under test.
"""
import ast
import dataclasses
import hashlib
import json
import math
import os
import subprocess
import sys
from fractions import Fraction

import numpy as np
import pytest

from mfa_instrument.f10 import config as C
from mfa_instrument.f10 import measures as M
from mfa_instrument.f10 import recorder as R
from mfa_instrument.f10 import streams as S

HERE = os.path.dirname(os.path.abspath(__file__))
INSTRUMENT = os.path.dirname(HERE)
MFA = os.path.dirname(INSTRUMENT)
F10_DIR = os.path.join(INSTRUMENT, "mfa_instrument", "f10")
M1_FILES = ("__init__.py", "config.py", "streams.py", "measures.py", "recorder.py")
SCORES = ("D1", "D2", "D2a", "L_1", "L_4", "L_16", "D3")
ACCS = ("acc_D1", "acc_D2", "acc_L1", "acc_L4", "acc_L16")


def lf_sha256(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read().replace(b"\r\n", b"\n")).hexdigest()


def phase0_stream(*rest):
    """A phase 0 stream. The only way this file builds a generator through the module."""
    return S.F10Stream(S.make_key(0, *rest))



def bernoulli_history(stream, ticks, rows, cols, p):
    return stream.random((ticks, rows, cols)) < p


# ---------------------------------------------------------------------------------------------------
# A. Declarations, specification, critical values, floors
# ---------------------------------------------------------------------------------------------------
def test_frozen_identity_holds():
    ident = C.verify_frozen_identity()
    assert ident["version"] == "f10_dependence_v1"
    assert ident["spec_sha256"] == C.specification().sha256 == C.F10_SPEC_SHA256_LITERAL
    assert ident["declaration_sha256"] == C.frozen_digest(C.F10_DECLARATION) == C.F10_DECLARATION_SHA256_LITERAL
    assert ident["contract_sha256"] == "b544fe8d64aa2cca21b8f12f81156295f1459b41a420280cf3fd8ea8e3764f14"


def test_identity_literals_are_the_committed_files():
    contracts = os.path.join(MFA, "contracts", "flight10")
    assert lf_sha256(os.path.join(contracts, "FLIGHT_10_CONTRACT_v0_2.md")) == C.F10_CONTRACT_SHA256
    assert lf_sha256(os.path.join(contracts, "FLIGHT_10_FREEZE_RECORD.md")) == C.F10_FREEZE_RECORD_SHA256
    assert [tag for tag, _, _ in C.F10_IMPORTED_SOURCE_SHA256] == ["S2", "S3", "S5"]
    for _, rel, digest in C.F10_IMPORTED_SOURCE_SHA256:
        assert lf_sha256(os.path.join(INSTRUMENT, *rel.split("/"))) == digest, rel
    with open(os.path.join(contracts, "FLIGHT_10_CONTRACT_v0_2.md"), "rb") as fh:
        text = fh.read().decode("utf-8")
    for _, _, digest in C.F10_IMPORTED_SOURCE_SHA256:                # the contract's own §0 states the three identities
        assert digest in text


def test_specification_is_canonical_json_with_the_settings():
    spec = C.specification()
    body = spec.as_dict()
    assert body["type"] == "F10DependenceSpec" and body["version"] == 1 and set(body) == {"type", "version", "settings"}
    assert spec.canonical == json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False).encode("ascii")
    assert hashlib.sha256(spec.canonical).hexdigest() == spec.sha256
    s = body["settings"]
    assert set(s) == {"measurements", "estimator", "qualification", "fixtures", "recorder_check", "lattice", "floors",
                      "calibration", "match", "primary", "reported_not_gated", "streams", "budget"}
    assert s["measurements"]["lags"] == [1, 4, 16] and s["measurements"]["names"] == list(SCORES)
    assert s["estimator"]["pairs_per_mean"] == 24 and s["estimator"]["degrees_of_freedom"] == 23
    assert [(c["use"], c["value"]) for c in s["estimator"]["critical_values"]] == [
        ("ordinary", 2.068657610419), ("ordering", 2.709720420119), ("match", 3.103996963141)]
    assert s["qualification"]["grid"] == 8 and s["qualification"]["states_per_history"] == 4096 and s["qualification"]["intervals"] == 78
    assert s["lattice"]["grid"] == 32 and s["lattice"]["gains"] == [0.0, 0.1, 0.2] and s["lattice"]["targets"] == [0.25, 0.5]
    assert s["lattice"]["advances"] == 5120 and s["lattice"]["retained_ticks"] == [1025, 5120] and s["lattice"]["mu"] == 0.2
    assert s["calibration"]["candidates"] == 9 and s["calibration"]["target_totals"] == [4194304, 8388608]
    assert s["match"]["band"] == 0.03 and s["primary"]["delta"] == 0.001 and s["primary"]["endpoint"] == "D1"
    assert s["streams"]["label"] == [10, 20261208] and s["streams"]["counts"] == [624, 144, 288, 2] and s["streams"]["distinct_keys"] == 1058
    assert s["budget"] == {"qualification_histories": 624, "calibration_trajectories": 144, "evaluation_trajectories": 288, "lattice_advances": 2211840,
                           "on_off_executions": 4}
    assert s["streams"]["pre_run_boundary"]["max_grid"] == 8 and s["streams"]["pre_run_boundary"]["max_advances"] == 64
    assert set(s["qualification"]["row1_rules"]) == {"qualified", "disagreement", "unresolved"} and len(s["match"]["rules"]) == 7
    assert C.specification().canonical == spec.canonical              # a fresh object each call, the same bytes
    with pytest.raises(dataclasses.FrozenInstanceError):
        spec.canonical = b"{}"


def test_specification_carries_the_settings_found_missing_in_round_1():
    """L2 round 1, D3. Expectations typed here from contract sections 5.1, 5.2, 5.3, 5.7 and 6.4; the identity alone would not show an omission."""
    s = C.specification().as_dict()["settings"]
    critical = {c["use"]: c["value"] for c in s["estimator"]["critical_values"]}
    lattice = s["lattice"]
    assert lattice["conditions"]["bases"] == {"v": 1.0, "u": 1.0, "r": 1.0} and lattice["conditions"]["lambda"] == 1.0      # section 5.1
    assert lattice["conditions"]["Q"] == "off" and "lambda_i = 1 throughout" in lattice["conditions"]["rule"]
    assert lattice["geometry"] == "32x32 periodic Moore lattice" and lattice["arms"] == 6
    assert "literal gains" in lattice["gain_rule"] and "no spectral gain normalization" in lattice["gain_rule"]
    assert "including through any zero-activity period" in lattice["uniform_rule"] and "unused streams" in lattice["evaluation_streams"]
    reported = s["reported_not_gated"]                                                                                    # section 5.7
    assert reported["quantities"] == ["D2", "D2a", "L_1", "L_4", "L_16", "D3"] and "D1" not in reported["quantities"]
    assert reported["adjacent_contrasts"] == [[0, 1, 0], [0, 2, 1], [1, 1, 0], [1, 2, 1]]
    assert reported["critical_value"] == "ordinary" and critical[reported["critical_value"]] == 2.068657610419
    assert reported["gate"] == "none" and "no all-three requirement" in reported["rule"] and "ordinary uncertainty" in reported["rule"]
    primary = s["primary"]                                                                                                # section 5.5: the ordering value is D1's alone
    assert primary["critical_value"] == "ordering" and critical[primary["critical_value"]] == 2.709720420119
    assert primary["contrasts"] == [[0, 1, 0], [0, 2, 1], [1, 1, 0], [1, 2, 1]] and primary["endpoint"] == "D1"
    assert reported["critical_value"] != primary["critical_value"] and "reported_not_gated" not in primary
    assert s["qualification"]["critical_value"] == "ordinary" and s["match"]["critical_value"] == "match" and critical["match"] == 3.103996963141
    calibration = s["calibration"]                                                                                        # section 5.3
    assert calibration["flag"] == 0.03 and "more than .03" in calibration["flag_rule"] and "strictly" in calibration["flag_rule"]
    assert "the flag changes nothing" in calibration["flag_rule"] and "evaluated anyway" in calibration["flag_rule"]
    assert "not as proof that no floor could work" in calibration["no_match"] and "terminal" in calibration["terminal"]
    assert "analytical eta_ind(p)" in s["floors"]["g0"] and "no search" in s["floors"]["g0"]                                # section 5.2
    assert "the expressions govern" in s["floors"]["of_record"]
    rule = s["streams"]["pre_run_boundary"]["rule"]                                                                       # section 6.4
    assert "once any output of phases 1 to 3 exists, no declaration is changed" in rule
    assert "no key of phases 1 to 4 is replayed outside the run of record" in rule
    assert s["streams"]["ids"]["unused"] == "every unused element is zero, the evaluation floor_id included"
    assert s["estimator"]["missing"] == "missing samples are never silently omitted"
    assert "no library quantile" in s["estimator"]["critical_value_rule"] and "24 pair scores" in s["estimator"]["replicates"]
    assert "transient diagnostic" in lattice["halves_rule"] and "read only after qualification" in primary["read"]


def test_a_changed_literal_is_refused(monkeypatch):
    monkeypatch.setattr(C, "F10_DELTA", 0.002)
    with pytest.raises(C.F10ConfigError, match="specification differs"):
        C.verify_frozen_identity()
    monkeypatch.undo()
    monkeypatch.setattr(C, "F10_DECLARATION", C.F10_DECLARATION[:1] + (("contract_sha256", "0" * 63 + "1"),) + C.F10_DECLARATION[2:])
    with pytest.raises(C.F10ConfigError, match="declaration differs"):
        C.verify_frozen_identity()
    monkeypatch.undo()
    monkeypatch.setattr(C, "F10_DECLARATION_SHA256_LITERAL", "0" * 64)
    with pytest.raises(C.F10ConfigError, match="no sentinel"):
        C.verify_frozen_identity()
    monkeypatch.undo()
    monkeypatch.setattr(C, "F10_STREAM_COUNTS", (624, 144, 288, 3))
    with pytest.raises(C.F10ConfigError, match="stream counts"):
        C.verify_frozen_identity()
    monkeypatch.undo()
    monkeypatch.setattr(C, "F10_RETAIN_FIRST", 1024)
    with pytest.raises(C.F10ConfigError, match="retained segment"):
        C.verify_frozen_identity()
    monkeypatch.undo()
    monkeypatch.setattr(C, "F10_REPORTED_CRITICAL_VALUE", "ordering")
    with pytest.raises(C.F10ConfigError, match="ordinary uncertainty"):
        C.verify_frozen_identity()
    monkeypatch.undo()
    monkeypatch.setattr(C, "F10_Q_OPERATOR", "on")
    with pytest.raises(C.F10ConfigError, match="fixed uniform conditions"):
        C.verify_frozen_identity()
    monkeypatch.undo()
    assert C.verify_frozen_identity()["version"] == C.F10_VERSION


def test_float_literals_have_their_declared_text():
    expected = {"F10_T_ORDINARY": "2.068657610419", "F10_T_ORDERING": "2.709720420119", "F10_T_MATCH": "3.103996963141",
                "F10_MU": "0.2", "F10_LAMBDA": "1.0", "F10_DELTA": "0.001", "F10_MATCH_BAND": "0.03", "F10_CAL_FLAG": "0.03",
                "F10_FIXTURE_TOL": "1e-12", "F10_RECORDER_CHECK_START_P": "0.25"}
    for name, text in expected.items():
        value = getattr(C, name)
        assert isinstance(value, float) and repr(value) == text, name
    assert [repr(g) for g in C.F10_GAINS] == ["0.0", "0.1", "0.2"] and [repr(p) for p in C.F10_TARGETS] == ["0.25", "0.5"]
    assert C.F10_RECORDER_CHECK_CASES == ((0, 0.02, 0.0), (1, 0.02, 0.2))
    assert C.F10_DT == 1 and isinstance(C.F10_DT, int)


def test_the_thirteen_cases_are_the_contracts_table():
    table = [  # contract §4.1: case, construction, parameters, tolerance
        (1, "independent_markov", {"p": .25, "r_M": 0.0}, .002), (2, "independent_markov", {"p": .25, "r_M": .8}, .002),
        (3, "independent_markov", {"p": .5, "r_M": 0.0}, .002), (4, "independent_markov", {"p": .5, "r_M": .8}, .002),
        (5, "shared_iid_mixture", {"p": .25, "theta": .5}, .005), (6, "shared_iid_mixture", {"p": .25, "theta": 1.0}, .005),
        (7, "shared_iid_mixture", {"p": .5, "theta": .5}, .005), (8, "shared_iid_mixture", {"p": .5, "theta": 1.0}, .005),
        (9, "shared_markov", {"p": .25, "r_M": .8}, .010), (10, "shared_markov", {"p": .5, "r_M": .8}, .010),
        (11, "local_pairs_shared", {}, .002), (12, "distant_pairs_shared", {}, .002), (13, "local_pairs_complementary", {}, .002)]
    assert [(c, k, dict(par), tol) for c, k, par, tol in C.F10_CASES] == table
    for kind in ("independent_markov", "shared_iid_mixture"):         # reading R1: parameter tuples ascend lexicographically
        tuples = [tuple(v for _, v in par) for _, k, par, _ in C.F10_CASES if k == kind]
        assert tuples == sorted(tuples)
    assert C.F10_QUAL_QUANTITIES == ("D1", "D2a", "L_1", "L_4", "L_16", "D3") and len(C.F10_CASES) * len(C.F10_QUAL_QUANTITIES) == 78
    assert [(n, t) for n, t, _, _ in C.F10_FIXTURES] == [("F1", 64), ("F2", 64), ("F3", 64), ("F4", 64), ("F5", 16), ("F6", 64)]


def test_derived_counts_of_appendix_a5():
    assert 13 * 24 * 2 == 624 == C.F10_STREAM_COUNTS[0] and 2 * 2 * 9 * 4 == 144 == C.F10_STREAM_COUNTS[1]
    assert 2 * 3 * 24 * 2 == 288 == C.F10_STREAM_COUNTS[2] and C.F10_STREAM_COUNTS[3] == 2 and sum(C.F10_STREAM_COUNTS) == 1058
    assert (144 + 288) * 5120 == 2211840 == C.F10_BUDGET_LATTICE_ADVANCES and C.F10_LATTICE_GRIDS_PER_STREAM == 5121
    assert C.F10_CAL_CELL_TICKS == 4 * 1024 * 4096 == 16777216 and C.F10_PAIR_CELL_TICKS == 2 * 1024 * 4096 == 8388608
    assert 624 * (64 * 4096 // 8) == 20447232 and 288 * (1024 * 4096 // 8) == 150994944
    assert C.F10_HALVES == ((1025, 3072), (3073, 5120)) and C.F10_CAL_COMBINATIONS == ((0, 1), (0, 2), (1, 1), (1, 2))
    assert C.F10_CONTRASTS == ((0, 1, 0), (0, 2, 1), (1, 1, 0), (1, 2, 1))
    assert C.F10_ROW1_VALUES == ("qualified", "disagreement", "unresolved")
    assert C.F10_ROW2_VALUES == ("ordered", "not ordered at the declared resolution", "cannot tell")


def _t_cdf(x, nu=23):
    const = math.gamma((nu + 1) / 2) / (math.sqrt(nu * math.pi) * math.gamma(nu / 2))
    nodes, weights = np.polynomial.legendre.leggauss(200)
    t = 0.5 * x * (nodes + 1.0)
    return 0.5 + 0.5 * x * float(np.sum(weights * const * (1.0 + t * t / nu) ** (-(nu + 1) / 2)))


def _t_quantile(prob):
    lo, hi = 0.0, 10.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if _t_cdf(mid) < prob else (lo, mid)
    return 0.5 * (lo + hi)


def test_critical_values_against_an_independent_quadrature():
    for literal, prob in ((C.F10_T_ORDINARY, .975), (C.F10_T_ORDERING, 1 - .05 / 8), (C.F10_T_MATCH, 1 - .05 / 20)):
        assert abs(_t_quantile(prob) - literal) < 5e-12
    assert [(u, v) for u, _, v in C.F10_CRITICAL_VALUES] == [("ordinary", 2.068657610419), ("ordering", 2.709720420119), ("match", 3.103996963141)]


def test_floor_expressions_of_section_5_2():
    q = C.q_deact()
    assert math.isclose(q, 0.18126924692201818, rel_tol=1e-14) and q == 1.0 - math.exp(-0.2 * 1)
    assert math.isclose(C.stationary_ceiling(), 0.84654705318508572, rel_tol=1e-14)
    assert math.isclose(C.eta_ind(0.25), 0.062325592598896105, rel_tol=1e-14) and math.isclose(C.eta_ind(0.5), 0.2, rel_tol=1e-14)
    for p in C.F10_TARGETS:                                           # the floor makes Bernoulli(p) stationary at g = 0
        assert abs((1.0 - p) * (1.0 - math.exp(-C.eta_ind(p))) - p * q) < 1e-15
        assert p < C.stationary_ceiling()
    for bad in (C.stationary_ceiling(), 0.9, 1.0, -0.1, float("nan"), float("inf"), 1, True, "0.25"):
        with pytest.raises(C.F10ConfigError):
            C.eta_ind(bad)
    for target_id, p in enumerate(C.F10_TARGETS):
        floors = [C.candidate_floor(target_id, j) for j in range(9)]
        assert floors[0] == 0.0 and floors[8] == C.eta_ind(p) and floors == sorted(floors) and len(set(floors)) == 9
        assert all(f == j * C.eta_ind(p) / 8 for j, f in enumerate(floors))
    for target_id, j, floor in ((0, 5, .03895350), (0, 2, .01558140), (1, 6, .15), (1, 4, .1)):     # Appendix A.6, floor column
        assert abs(C.candidate_floor(target_id, j) - floor) < 5e-9
    for bad in ((2, 0), (-1, 0), (0, 9), (0, -1), (True, 0), (0, True), (0.0, 0), (0, 1.0)):
        with pytest.raises(C.F10ConfigError):
            C.candidate_floor(*bad)


# ---------------------------------------------------------------------------------------------------
# B. Streams
# ---------------------------------------------------------------------------------------------------
def _expected_keys(phase):
    if phase == 1:
        return [(10, 20261208, 1, c, 0, 0, 0, r, k) for c in range(1, 14) for r in range(24) for k in (0, 1)]
    if phase == 2:
        return [(10, 20261208, 2, 0, t, g, f, r, 0) for t in (0, 1) for g in (1, 2) for f in range(9) for r in range(4)]
    if phase == 3:
        return [(10, 20261208, 3, 0, t, g, 0, r, k) for t in (0, 1) for g in (0, 1, 2) for r in range(24) for k in (0, 1)]
    return [(10, 20261208, 4, 0, 0, 0, 0, 0, 0), (10, 20261208, 4, 1, 0, 0, 0, 0, 0)]


def _no_seed_sequence(monkeypatch):
    def refuse(*args, **kwargs):
        raise AssertionError("a SeedSequence was built")
    monkeypatch.setattr(np.random, "SeedSequence", refuse)


def test_declared_keys_are_the_1058_tuples_of_section_6_1(monkeypatch):
    _no_seed_sequence(monkeypatch)                                   # enumeration and checking build no SeedSequence
    everything = []
    for phase, count in ((1, 624), (2, 144), (3, 288), (4, 2)):
        keys = list(S.declared_keys(phase))
        assert keys == _expected_keys(phase) and len(keys) == count == S.declared_count(phase)
        assert all(S.check_key(k) == k and S.check_key(list(k)) == k and S.is_of_record(k) for k in keys)
        assert all(type(x) is int for k in keys for x in k)
        everything += keys
    assert len(everything) == len(set(everything)) == 1058
    assert S.make_key(1, 13, 0, 0, 0, 23, 1) == (10, 20261208, 1, 13, 0, 0, 0, 23, 1)
    assert S.make_key(2, 0, 1, 2, 8, 3) == (10, 20261208, 2, 0, 1, 2, 8, 3, 0)
    assert S.make_key(3, 0, 1, 2, 0, 23, 1) == (10, 20261208, 3, 0, 1, 2, 0, 23, 1)
    assert S.make_key(4, 1) == (10, 20261208, 4, 1, 0, 0, 0, 0, 0)
    assert S.make_key(0, 7, 6, 5, 4, 3, 2) == (10, 20261208, 0, 7, 6, 5, 4, 3, 2) and not S.is_of_record(S.make_key(0))
    assert S.KEY_LENGTH == 9
    for phase in (0, 5, -1):
        with pytest.raises(S.F10StreamError):
            S.declared_count(phase)
        with pytest.raises(S.F10StreamError):
            list(S.declared_keys(phase))


def test_undeclared_keys_are_refused():
    bad = [
        (10, 20261208, 1, 0, 0, 0, 0, 0, 0), (10, 20261208, 1, 14, 0, 0, 0, 0, 0), (10, 20261208, 1, 1, 1, 0, 0, 0, 0),
        (10, 20261208, 1, 1, 0, 1, 0, 0, 0), (10, 20261208, 1, 1, 0, 0, 1, 0, 0), (10, 20261208, 1, 1, 0, 0, 0, 24, 0),
        (10, 20261208, 1, 1, 0, 0, 0, 0, 2), (10, 20261208, 2, 1, 0, 1, 0, 0, 0), (10, 20261208, 2, 0, 2, 1, 0, 0, 0),
        (10, 20261208, 2, 0, 0, 0, 0, 0, 0), (10, 20261208, 2, 0, 0, 3, 0, 0, 0), (10, 20261208, 2, 0, 0, 1, 9, 0, 0),
        (10, 20261208, 2, 0, 0, 1, 0, 4, 0), (10, 20261208, 2, 0, 0, 1, 0, 0, 1), (10, 20261208, 3, 1, 0, 0, 0, 0, 0),
        (10, 20261208, 3, 0, 2, 0, 0, 0, 0), (10, 20261208, 3, 0, 0, 3, 0, 0, 0), (10, 20261208, 3, 0, 0, 0, 1, 0, 0),
        (10, 20261208, 3, 0, 0, 0, 0, 24, 0), (10, 20261208, 3, 0, 0, 0, 0, 0, 2), (10, 20261208, 4, 2, 0, 0, 0, 0, 0),
        (10, 20261208, 4, 0, 1, 0, 0, 0, 0), (10, 20261208, 4, 0, 0, 0, 0, 1, 0), (10, 20261208, 4, 0, 0, 0, 0, 0, 1),
        (10, 20261208, 5, 0, 0, 0, 0, 0, 0), (10, 20261208, -1, 0, 0, 0, 0, 0, 0), (10, 20261208, 1, -1, 0, 0, 0, 0, 0),
        (9, 20261208, 1, 1, 0, 0, 0, 0, 0), (10, 20261209, 1, 1, 0, 0, 0, 0, 0), (10, 20261208, 0, -1, 0, 0, 0, 0, 0),
        (10, 20261208, 0, 2 ** 32, 0, 0, 0, 0, 0), (10, 20261208, 1, 1, 0, 0, 0, 0), (10, 20261208, 1, 1, 0, 0, 0, 0, 0, 0),
        (10, 20261208, 1, 1.0, 0, 0, 0, 0, 0), (10, 20261208, 1, True, 0, 0, 0, 0, 0), (10, 20261208, 0, "1", 0, 0, 0, 0, 0),
        "key", None, 7, np.array([10, 20261208, 0, 0, 0, 0, 0, 0, 0]),
    ]
    for key in bad:
        with pytest.raises(S.F10StreamError):
            S.check_key(key)
    assert S.check_key((10, 20261208, 0, 2 ** 32 - 1, 0, 0, 0, 0, 0))[3] == 2 ** 32 - 1
    assert S.check_key([np.int64(10), np.int64(20261208), np.int64(0), 0, 0, 0, 0, 0, 0]) == (10, 20261208, 0, 0, 0, 0, 0, 0, 0)


def test_keys_of_record_are_never_instantiated_here(monkeypatch):
    """§6.4. Every one of the 1,058 keys is refused a generator, and no SeedSequence is built in the attempt."""
    _no_seed_sequence(monkeypatch)
    for phase in (1, 2, 3, 4):
        for key in S.declared_keys(phase):
            with pytest.raises(S.F10StreamError, match="only in the run of record"):
                S.generator_from_key(key)
            with pytest.raises(S.F10StreamError, match="only in the run of record"):
                S.F10Stream(key)
    key = S.make_key(4, 1)
    for not_true in (1, "yes", False, None):                         # only the literal True is the run of record
        with pytest.raises(S.F10StreamError, match="only in the run of record"):
            S.generator_from_key(key, run_of_record=not_true)


def _calls_asking_for_a_stream_of_record(path):
    with open(path, "rb") as fh:
        tree = ast.parse(fh.read().decode("utf-8"))
    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            for kw in node.keywords:
                if kw.arg == "run_of_record" and isinstance(kw.value, ast.Constant) and kw.value.value is True:
                    hits.append(node.lineno)
    return hits


def test_no_file_of_m1_asks_for_a_stream_of_record():
    for name in M1_FILES:
        assert _calls_asking_for_a_stream_of_record(os.path.join(F10_DIR, name)) == [], name
    assert _calls_asking_for_a_stream_of_record(os.path.abspath(__file__)) == []


def test_a_stream_is_the_declared_generator():
    key = S.make_key(0, 3, 1, 4, 1, 5, 9)
    drawn = S.F10Stream(key).random(64)
    declared = np.random.Generator(np.random.PCG64(np.random.SeedSequence(key))).random(64)       # the contract's expression, with the tuple
    assert drawn.dtype == np.float64 and np.array_equal(drawn, declared)
    assert np.array_equal(S.generator_from_key(list(key)).random(64), declared)
    raw = np.random.PCG64(np.random.SeedSequence(list(key))).random_raw(64)
    assert np.array_equal(drawn, (raw >> np.uint64(11)).astype(np.float64) * 2.0 ** -53)        # the 53-bit uniforms of PCG64's raw words
    assert drawn.min() >= 0.0 and drawn.max() < 1.0
    other = S.F10Stream(S.make_key(0, 3, 1, 4, 1, 5, 8)).random(64)
    assert not np.array_equal(drawn, other)
    a, b = S.F10Stream(key), S.F10Stream(key)
    assert np.array_equal(a.random((3, 4, 5)).reshape(-1), b.random(60)) and a.state() == b.state()   # a grid is the same draws in order


def test_a_stream_counts_draws_and_offers_one_sampler():
    s = phase0_stream(1)
    assert s.draws == 0 and s.key == (10, 20261208, 0, 1, 0, 0, 0, 0, 0)
    assert s.random(5).shape == (5,) and s.draws == 5
    assert s.random((2, 3)).shape == (2, 3) and s.draws == 11
    assert s.random((4, 8, 8)).shape == (4, 8, 8) and s.draws == 11 + 256
    for shape in (0, -1, (), (2, 0), (2, -3), 2.0, True, (2, True), [2, 3], None, "3"):
        with pytest.raises(S.F10StreamError):
            s.random(shape)
    assert s.draws == 267                                             # a refused draw draws nothing
    assert sorted(n for n in dir(S.F10Stream) if not n.startswith("_")) == ["draws", "key", "random", "state"]
    with pytest.raises(AttributeError):
        s.extra = 1
    state = s.state()
    state["state"]["state"] = 0                                       # a copy: changing it changes nothing
    twin = phase0_stream(1)
    twin.random(267)
    assert s.state() == twin.state() and s.state() != state
    assert np.array_equal(s.random(3), twin.random(3))


# ---------------------------------------------------------------------------------------------------
# C. Measures
# ---------------------------------------------------------------------------------------------------
def _edges_by_hand(rows, cols):
    pairs = set()
    for i in range(rows * cols):
        for j in range(i + 1, rows * cols):
            (m1, n1), (m2, n2) = divmod(i, cols), divmod(j, cols)
            dm = min((m1 - m2) % rows, (m2 - m1) % rows)
            dn = min((n1 - n2) % cols, (n2 - n1) % cols)
            if max(dm, dn) == 1:
                pairs.add((i, j))
    return sorted(pairs)


def test_edge_set_holds_each_unordered_moore_pair_once():
    for rows, cols in ((8, 8), (3, 3), (5, 7), (3, 4), (2, 2), (1, 2), (2, 1), (1, 3), (2, 5), (1, 1), (4, 1)):
        e = M.edge_pairs(rows, cols)
        assert e.dtype == np.int64 and e.ndim == 2 and e.shape[1] == 2
        got = [tuple(int(x) for x in row) for row in e]
        assert got == _edges_by_hand(rows, cols), (rows, cols)
        assert all(i < j for i, j in got) and len(got) == len(set(got))
        if rows >= 3 and cols >= 3:
            assert len(got) == 4 * rows * cols
            assert np.array_equal(np.bincount(e.reshape(-1), minlength=rows * cols), np.full(rows * cols, 8))
        assert got == sorted(M._direct_neighbour_pairs(rows, cols))   # the explicit scorer's own enumeration gives the same set
    assert len(M.edge_pairs(8, 8)) == 256 and len(M.edge_pairs(32, 32)) == 4096 and len(M.edge_pairs(1, 1)) == 0
    for bad in ((0, 8), (8, 0), (-1, 8), (8.0, 8), (True, 8)):
        with pytest.raises(M.F10InvalidInput):
            M.edge_pairs(*bad)


def test_fixture_histories_follow_their_formulas():
    t, m, n = np.indices((64, 8, 8))
    xa, xb = M.fixture_histories("F3")
    assert xa.dtype == np.bool_ and xb.dtype == np.bool_ and xa.shape == xb.shape == (64, 8, 8)
    assert np.array_equal(xa, (t + 3 * m + 5 * n) % 7 < 3) and np.array_equal(xb, (2 * t + m + 4 * n) % 11 < 5)
    fa, fb = M.fixture_histories("F4")
    assert np.array_equal(fa, np.isin(t % 3, (0, 1))) and np.array_equal(fb, ~fa)
    assert [int(fa[k, 0, 0]) - int(fb[k, 0, 0]) for k in range(6)] == [1, 1, -1, 1, 1, -1]
    ga, gb = M.fixture_histories("F5")
    assert ga.shape == (16, 8, 8) and np.array_equal(ga, xa[:16]) and np.array_equal(gb, xb[:16])
    for name, value in (("F1", False), ("F2", True)):
        ha, hb = M.fixture_histories(name)
        assert ha.shape == hb.shape == (64, 8, 8) and ha.dtype == np.bool_ and bool(ha.all()) is value and bool(ha.any()) is value and np.array_equal(ha, hb)
    sa, sb = M.fixture_histories("F6")
    assert sa.shape == (64, 7, 8) and sb.shape == (64, 8, 8)
    assert M.FIXTURE_NAMES == ("F1", "F2", "F3", "F4", "F5", "F6")
    with pytest.raises(M.F10InvalidInput):
        M.fixture_histories("F7")


F = Fraction
APPENDIX_A4 = {  # contract Appendix A.4: accumulators, then the seven exact values; None is "unavailable"
    "F1": ((0, 0, 0, 0, 0), (F(0), F(0), F(0), F(0), F(0), F(0), F(0))),
    "F2": ((0, 0, 0, 0, 0), (F(0), F(0), F(0), F(0), F(0), F(0), F(0))),
    "F3": ((-1298, -1814, -1546, 1138, -628),
           (F(-649, 16384), F(-907, 64), F(-907, 258048), F(-773, 32256), F(569, 30720), F(-157, 12288), F(-23507, 3870720))),
    "F4": ((16384, 258048, -10752, -10240, -8192), (F(1, 2), F(2016), F(1, 2), F(-1, 6), F(-1, 6), F(-1, 6), F(-1, 6))),
    "F5": ((-323, -454, -358, 217, None), (F(-323, 8192), F(-227, 16), F(-227, 64512), F(-179, 7680), F(217, 12288), None, None)),
}
F3_DECIMALS = {"D1": -.03961181640625, "D2": -14.171875, "L_1": -.0239645337301587, "L_4": .0185221354166667,
               "L_16": -.0127766927083333, "D3": -.00607303034060847}


@pytest.mark.parametrize("name", ["F1", "F2", "F3", "F4", "F5"])
def test_fixture_values_equal_appendix_a4(name):
    """The build test of §4.5: every fixture value held to the exact answers of Appendix A.4, by both scorers and through the recorder."""
    accs, values = APPENDIX_A4[name]
    xa, xb = M.fixture_histories(name)
    for score in (M.score_pair(xa, xb), M.direct_sum_score(xa, xb), R.score_recorded(R.record_history(xa), R.record_history(xb))):
        assert tuple(score.accumulators[a] for a in ACCS) == accs
        for key, exact in zip(SCORES, values):
            if exact is None:
                assert score.scores[key] is None and key in score.unavailable
            elif key == "D3":
                assert abs(score.scores[key] - float(exact)) <= 1e-12
            else:
                assert score.scores[key] == float(exact)              # one correctly rounded division of an integer by an integer
        assert score.ticks == xa.shape[0] and score.n_cells == 64 and score.n_edges == 256
    if name == "F3":
        for key, dec in F3_DECIMALS.items():
            assert abs(M.score_pair(xa, xb).scores[key] - dec) < 5e-16 * max(1.0, abs(dec)) + 5e-17
        assert M.direct_sums(xa, xb)["all_pairs_sum"] == -907           # acc_D2 = -1814 = 2 x -907


def test_the_harness_returns_the_prescribed_outcomes():
    results = R.run_fixtures()
    assert [r.name for r in results] == ["F1", "F2", "F3", "F4", "F5", "F6"] and all(r.passed for r in results)
    assert [r.outcome for r in results] == ["values", "values", "values", "values", "unavailable as prescribed", "refused as prescribed"]
    f3, f5, f6 = results[2], results[4], results[5]
    assert f3.direct is not None and all(abs(f3.recorded.scores[k] - f3.direct.scores[k]) <= 1e-12 for k in SCORES)
    assert set(f5.recorded.unavailable) == {"L_16", "D3"} and f5.recorded.scores["L_16"] is None and f5.recorded.scores["D3"] is None
    assert all(isinstance(f5.recorded.scores[k], float) for k in ("D1", "D2", "D2a", "L_1", "L_4"))
    assert f6.recorded is None and "different shapes" in f6.detail
    with pytest.raises(R.F10RecorderError):
        R.run_fixture("F7")


def test_the_harness_reports_an_outcome_that_is_not_the_prescribed_one(monkeypatch):
    real = M.fixture_histories

    def altered(name):
        xa, xb = real(name)
        if name == "F1":
            xa = xa.copy(); xa[5, 2, 3] = True; xa[5, 2, 4] = True       # two neighbours: one cell alone leaves every value 0
        elif name == "F2":
            xb = xb.copy(); xb[0, 0, 0] = False; xb[0, 0, 1] = False
        elif name == "F4":
            xa = xa.copy(); xa[10, 4, 4] = not xa[10, 4, 4]
        elif name == "F5":
            xa, xb = real("F3"); xa, xb = xa[:17].copy(), xb[:17].copy()
        elif name == "F6":
            xa = xb.copy()
        return xa, xb

    monkeypatch.setattr(M, "fixture_histories", altered)
    for name in ("F1", "F2", "F4", "F5", "F6"):
        result = R.run_fixture(name)
        assert result.passed is False and result.outcome == "not as prescribed", name
    assert R.run_fixture("F3").passed is True                         # F3 was not altered
    monkeypatch.undo()
    real_sums = M.direct_sums

    def wrong_sums(xa, xb):
        out = real_sums(xa, xb); out["all_pairs_sum"] += 1; return out

    monkeypatch.setattr(M, "direct_sums", wrong_sums)
    assert R.run_fixture("F3").passed is False                        # the finite-record identity is really compared
    monkeypatch.undo()

    def broken(xa, xb):
        raise RuntimeError("apparatus")

    monkeypatch.setattr(M, "score_pair", broken)
    for name in ("F1", "F6"):                                         # an unexpected exception is not turned into an outcome (§10.4)
        with pytest.raises(RuntimeError):
            R.run_fixture(name)


RANDOM_SHAPES = ((40, 8, 8), (20, 5, 7), (18, 3, 3), (17, 2, 2), (19, 1, 4), (33, 4, 1), (17, 1, 2), (16, 3, 3), (5, 3, 3), (1, 3, 3), (17, 1, 1))


@pytest.mark.parametrize("index,shape", list(enumerate(RANDOM_SHAPES)))
def test_the_two_scorers_agree_exactly(index, shape):
    stream = phase0_stream(100, index)
    xa, xb = bernoulli_history(stream, *shape, 0.4), bernoulli_history(stream, *shape, 0.6)
    fast, direct = M.score_pair(xa, xb), M.direct_sum_score(xa, xb)
    assert dict(fast.accumulators) == dict(direct.accumulators) and dict(fast.scores) == dict(direct.scores)
    assert dict(fast.unavailable) == dict(direct.unavailable) and fast.n_edges == direct.n_edges == len(_edges_by_hand(shape[1], shape[2]))
    ticks, n = shape[0], shape[1] * shape[2]
    d = xa.astype(np.int64).reshape(ticks, n) - xb.astype(np.int64).reshape(ticks, n)
    if n >= 2:                                                        # the finite-record identities of §2 and §3.2, in integers
        every = sum(int((d[:, i] * d[:, j]).sum()) for i in range(n) for j in range(i + 1, n))
        assert fast.accumulators["acc_D2"] == 2 * every == 2 * M.direct_sums(xa, xb)["all_pairs_sum"]
        edges = set(_edges_by_hand(shape[1], shape[2]))
        outside = sum(int((d[:, i] * d[:, j]).sum()) for i in range(n) for j in range(i + 1, n) if (i, j) not in edges)
        if edges:
            assert fast.accumulators["acc_D2"] == 2 * fast.accumulators["acc_D1"] + 2 * outside


def test_scores_are_single_divisions_of_the_accumulators():
    stream = phase0_stream(101)
    xa, xb = bernoulli_history(stream, 50, 5, 6, 0.5), bernoulli_history(stream, 50, 5, 6, 0.3)
    s = M.score_pair(xa, xb)
    t, n, e = 50, 30, 120
    a = s.accumulators
    assert s.n_edges == e and all(type(a[k]) is int for k in ACCS) and all(type(s.scores[k]) is float for k in SCORES)
    assert s.scores["D1"] == a["acc_D1"] / (2 * t * e) and s.scores["D2"] == a["acc_D2"] / (2 * t)
    assert s.scores["D2a"] == a["acc_D2"] / (2 * t * n * (n - 1))
    assert all(s.scores["L_%d" % lag] == a["acc_L%d" % lag] / (4 * e * (t - lag)) for lag in (1, 4, 16))
    assert s.scores["D3"] == ((s.scores["L_1"] + s.scores["L_4"]) + s.scores["L_16"]) / 3.0
    assert s.value("D1") == s.scores["D1"]
    for mapping in (s.accumulators, s.scores, s.unavailable):
        with pytest.raises(TypeError):
            mapping["D1"] = 0
    with pytest.raises(Exception):
        s.ticks = 1


def test_hand_cases_for_sign_and_scale():
    xa = np.array([[[1, 0]]], dtype=bool); xb = np.array([[[0, 1]]], dtype=bool)        # T = 1, a 1x2 grid: delta = (+1, -1)
    s = M.score_pair(xa, xb)
    assert dict(s.accumulators) == {"acc_D1": -1, "acc_D2": -2, "acc_L1": None, "acc_L4": None, "acc_L16": None}
    assert s.scores["D1"] == -0.5 and s.scores["D2"] == -1.0 and s.scores["D2a"] == -0.5 and s.n_edges == 1
    assert set(s.unavailable) == {"L_1", "L_4", "L_16", "D3"}
    xa = np.array([[[1, 0]], [[0, 0]]], dtype=bool); xb = np.array([[[0, 0]], [[0, 1]]], dtype=bool)   # delta(0) = (1, 0), delta(1) = (0, -1)
    s = M.score_pair(xa, xb)
    assert s.accumulators["acc_D1"] == 0 and s.accumulators["acc_D2"] == 0 and s.accumulators["acc_L1"] == -1
    assert s.scores["L_1"] == -1 / (4 * 1 * 1) and s.scores["D2"] == 0.0 and s.scores["D1"] == 0.0
    ones, zeros = np.ones((40, 8, 8), dtype=bool), np.zeros((40, 8, 8), dtype=bool)     # delta = +1 everywhere: outside any population range
    for a, b in ((ones, zeros), (zeros, ones)):
        s = M.score_pair(a, b)
        assert s.accumulators["acc_D1"] == 40 * 256 and s.accumulators["acc_D2"] == 40 * (64 * 64 - 64)
        assert [s.accumulators["acc_L%d" % lag] for lag in (1, 4, 16)] == [2 * 256 * (40 - lag) for lag in (1, 4, 16)]
        assert s.scores["D1"] == 0.5 and s.scores["D2"] == 2016.0 and s.scores["D2a"] == 0.5 and s.scores["D3"] == 0.5


def test_lag_sums_do_not_wrap_from_the_end_to_the_beginning():
    for lag in (1, 4, 16):
        ticks = 40
        xa = np.zeros((ticks, 8, 8), dtype=bool); xb = np.zeros((ticks, 8, 8), dtype=bool)
        xa[0] = True; xa[ticks - lag] = True                          # a wrapped sum would pair tick T - lag with tick 0
        s = M.score_pair(xa, xb)
        assert s.accumulators["acc_L%d" % lag] == 0 and M.direct_sum_score(xa, xb).accumulators["acc_L%d" % lag] == 0
        xa[lag] = True                                                # the unwrapped pair (0, lag) is counted, both orders, every edge
        assert M.score_pair(xa, xb).accumulators["acc_L%d" % lag] >= 2 * 256


def test_availability_is_by_component():
    def unavailable(ticks, rows, cols):
        z = np.zeros((ticks, rows, cols), dtype=bool)
        s = M.score_pair(z, z)
        assert {k for k in SCORES if s.scores[k] is None} == set(s.unavailable)
        assert dict(M.direct_sum_score(z, z).unavailable) == dict(s.unavailable)
        return set(s.unavailable)
    assert unavailable(0, 8, 8) == set(SCORES)
    assert unavailable(1, 8, 8) == {"L_1", "L_4", "L_16", "D3"}
    assert unavailable(2, 8, 8) == unavailable(4, 8, 8) == {"L_4", "L_16", "D3"}
    assert unavailable(5, 8, 8) == unavailable(16, 8, 8) == {"L_16", "D3"}
    assert unavailable(17, 8, 8) == unavailable(40, 8, 8) == set()
    assert unavailable(17, 1, 1) == set(SCORES)                       # no pair of cells and no edge
    assert unavailable(17, 1, 2) == set()
    z = np.zeros((16, 8, 8), dtype=bool)
    s = M.score_pair(z, z)
    assert s.accumulators["acc_L16"] is None and s.accumulators["acc_L4"] == 0 and s.scores["D1"] == 0.0


def test_invalid_input_is_refused():
    good = np.zeros((20, 8, 8), dtype=bool)
    nan = np.zeros((20, 8, 8)); nan[3, 3, 3] = np.nan
    inf = np.zeros((20, 8, 8)); inf[0, 0, 0] = np.inf
    two = np.zeros((20, 8, 8), dtype=np.int64); two[1, 1, 1] = 2
    neg = np.zeros((20, 8, 8), dtype=np.int64); neg[1, 1, 1] = -1
    bad = [good.tolist(), None, good[0], good.reshape(20, 64), good[:, :7, :], good[:19], np.zeros((20, 8, 8)), nan, inf, two, neg,
           good.astype(object), good.astype(np.complex128), good.astype("U1"), np.zeros((20, 0, 8), dtype=bool), np.zeros((20, 8, 8, 1), dtype=bool)]
    for x in bad:
        for pair in ((x, good), (good, x)):
            with pytest.raises(M.F10InvalidInput):
                M.score_pair(*pair)
            with pytest.raises(M.F10InvalidInput):
                M.direct_sum_score(*pair)
    with pytest.raises(M.F10InvalidInput, match="nonfinite"):
        M.score_pair(nan, good)
    with pytest.raises(M.F10InvalidInput, match="different shapes"):
        M.score_pair(np.zeros((64, 7, 8), dtype=bool), np.zeros((64, 8, 8), dtype=bool))


def test_integer_and_boolean_histories_score_alike():
    stream = phase0_stream(102)
    xa, xb = bernoulli_history(stream, 30, 8, 8, 0.5), bernoulli_history(stream, 30, 8, 8, 0.5)
    reference = M.score_pair(xa, xb)
    assert reference.accumulators["acc_D1"] != 0
    for dtype in (np.uint8, np.int8, np.uint64, np.int64):            # unsigned inputs would wrap under a careless subtraction
        s = M.score_pair(xa.astype(dtype), xb.astype(dtype))
        assert dict(s.accumulators) == dict(reference.accumulators) and dict(s.scores) == dict(reference.scores)
    d = M.signed_difference(xa, xb)
    assert d.dtype == np.int8 and d.shape == (30, 64) and set(np.unique(d)) <= {-1, 0, 1} and (d == -1).any()
    before = xa.copy()
    M.score_pair(xa, xb); M.direct_sum_score(xa, xb)
    assert np.array_equal(xa, before)


def test_estimators_on_planted_histories_under_phase_0():
    """A smoke test with wide margins, on planted data only (§6.4). The thirteen cases and their intervals are module M2's."""
    stream_a, stream_b = phase0_stream(103, 0), phase0_stream(103, 1)
    shared = [np.broadcast_to((s.random(4096) < 0.5)[:, None, None], (4096, 8, 8)).copy() for s in (stream_a, stream_b)]
    s = M.score_pair(*shared)                                          # every cell carries one fair iid signal: D1 = D2a = 1/4, lags 0
    assert abs(s.scores["D1"] - 0.25) < 0.03 and s.scores["D2a"] == s.scores["D1"] and abs(s.scores["D3"]) < 0.03
    independent = [bernoulli_history(st, 4096, 8, 8, 0.5) for st in (phase0_stream(104, 0), phase0_stream(104, 1))]
    s = M.score_pair(*independent)                                     # independent cells: all three are zero at the population level
    assert abs(s.scores["D1"]) < 0.005 and abs(s.scores["D2a"]) < 0.005 and abs(s.scores["D3"]) < 0.005
    assert stream_a.draws == stream_b.draws == 4096


# ---------------------------------------------------------------------------------------------------
# D. Recorder
# ---------------------------------------------------------------------------------------------------
def test_recorder_counts_retains_and_packs():
    history = bernoulli_history(phase0_stream(200), 40, 8, 8, 0.3)
    rec = R.Recorder(8, 8, 40, retain=(5, 20))
    for t in range(40):
        assert rec.observed == t and not rec.complete
        rec.observe(history[t])
    assert rec.complete and rec.shape == (8, 8) and rec.n_states == 40 and rec.retain == (5, 20) and rec.retained_ticks() == 16
    assert np.array_equal(rec.counts(), history.reshape(40, -1).sum(axis=1)) and rec.counts().dtype == np.int64
    assert np.array_equal(rec.retained_states(), history[5:21])
    assert len(rec.packed()) == 16 * 64 // 8 and rec.sha256() == hashlib.sha256(rec.packed()).hexdigest()
    assert rec.active_total(5, 20) == int(history[5:21].sum()) and rec.active_total(0, 39) == int(history.sum()) and rec.active_total(7, 7) == int(history[7].sum())
    counts = rec.counts(); counts[:] = -1
    assert rec.counts()[0] == int(history[0].sum())                   # a copy is handed out
    only = R.Recorder(8, 8, 40)
    for t in range(40):
        only.observe(history[t])
    assert only.retain is None and only.packed() == b"" and only.retained_ticks() == 0 and np.array_equal(only.counts(), rec.counts())
    assert only.retained_states().shape == (0, 8, 8)


def test_packing_layout():
    one = np.array([[[1, 0, 0, 0], [0, 0, 0, 1]]], dtype=bool)        # one tick, 2x4: row-major, most significant bit first
    assert R.pack_states(one) == b"\x81"
    two = np.array([[[1, 1, 0]], [[0, 0, 1]]], dtype=bool)            # two ticks, 1x3: 110 then 001, padded with zeros
    assert R.pack_states(two) == bytes([0b11000100])
    assert np.array_equal(R.unpack_states(b"\x81", 1, 2, 4), one) and np.array_equal(R.unpack_states(bytes([0b11000100]), 2, 1, 3), two)
    assert R.unpack_states(b"", 0, 8, 8).shape == (0, 8, 8)
    for packed, shape in ((bytes([0b11000101]), (2, 1, 3)), (b"\x81\x00", (1, 2, 4)), (b"", (1, 2, 4)), ("81", (1, 2, 4)), (b"\x81", (1, 0, 4)), (b"\x81", (-1, 2, 4))):
        with pytest.raises(R.F10RecorderError):
            R.unpack_states(packed, *shape)
    for bad in (one.astype(np.uint8), one[0], one.tolist()):
        with pytest.raises(R.F10RecorderError):
            R.pack_states(bad)
    history = bernoulli_history(phase0_stream(201), 33, 5, 7, 0.5)
    assert np.array_equal(R.unpack_states(R.pack_states(history), 33, 5, 7), history) and len(R.pack_states(history)) == (33 * 35 + 7) // 8


def test_record_sizes_of_section_8_2_on_planted_data():
    """Full-size memory and recording, on planted data under phase 0 (§6.4). No lattice."""
    q_history = bernoulli_history(phase0_stream(202), 4096, 8, 8, 0.25)
    rec = R.record_history(q_history)
    assert len(rec.packed()) == 32768 and rec.retained_ticks() == 4096 and np.array_equal(rec.retained_states(), q_history)
    stream = phase0_stream(203)
    lattice = R.Recorder(32, 32, 5121, retain=(1025, 5120))           # ticks 0 to 5,120; ticks 1,025 to 5,120 retained
    kept = []
    for tick in range(5121):
        state = stream.random((32, 32)) < 0.25
        lattice.observe(state)
        if tick in (1025, 3072, 3073, 5120):
            kept.append(state)
    assert stream.draws == 5121 * 1024 and lattice.complete and len(lattice.counts()) == 5121
    assert len(lattice.packed()) == 524288 and lattice.retained_ticks() == 4096
    states = lattice.retained_states()
    assert all(np.array_equal(states[i], k) for i, k in zip((0, 2047, 2048, 4095), kept))
    halves = [lattice.active_total(a, b) for a, b in C.F10_HALVES]
    assert sum(halves) == lattice.active_total(1025, 5120) == int(states.sum()) <= 1024 * 4096


def test_recorder_reads_and_copies_and_keeps_no_reference():
    history = bernoulli_history(phase0_stream(204), 6, 8, 8, 0.5)
    rec = R.Recorder(8, 8, 6, retain=(0, 5))
    for t in range(6):
        state = history[t].copy()
        state.flags.writeable = False                                 # a read-only live state is recorded: nothing is written to it
        rec.observe(state)
        assert np.array_equal(state, history[t])
    live = history[2].copy()
    other = R.Recorder(8, 8, 1, retain=(0, 0))
    other.observe(live)
    live[:] = ~live                                                   # the live state moves on; the record does not
    assert np.array_equal(other.retained_states()[0], history[2]) and int(other.counts()[0]) == int(history[2].sum())
    assert not any(isinstance(v, np.random.Generator) or isinstance(v, S.F10Stream) for v in vars(rec).values())


def test_recorder_refusals():
    good = np.zeros((8, 8), dtype=bool)
    for args in ((0, 8, 4), (8, 0, 4), (8, 8, 0), (8.0, 8, 4), (True, 8, 4), (8, 8, 4.0)):
        with pytest.raises(R.F10RecorderError):
            R.Recorder(*args)
    for retain in ((3, 2), (0, 4), (-1, 2), [0, 3], (0,), (0.0, 3), (True, 3), "all"):
        with pytest.raises(R.F10RecorderError):
            R.Recorder(8, 8, 4, retain=retain)
    rec = R.Recorder(8, 8, 2, retain=(0, 1))
    for state in (good.astype(np.uint8), good[:7], good.tolist(), np.zeros((8, 8, 1), dtype=bool), None):
        with pytest.raises(R.F10RecorderError):
            rec.observe(state)
    assert rec.observed == 0
    rec.observe(good)
    with pytest.raises(R.F10RecorderError):
        rec.active_total(0, 1)                                        # tick 1 has not been given
    with pytest.raises(R.F10RecorderError):
        R.score_recorded(rec, rec)                                    # not complete
    rec.observe(good)
    with pytest.raises(R.F10RecorderError):
        rec.observe(good)                                             # all states already given
    for bad in ((1, 0), (-1, 1), (0, 2), (0.0, 1), (True, 1)):
        with pytest.raises(R.F10RecorderError):
            rec.active_total(*bad)
    counts_only = R.Recorder(8, 8, 2)
    counts_only.observe(good); counts_only.observe(good)
    with pytest.raises(R.F10RecorderError):
        R.score_recorded(rec, counts_only)
    with pytest.raises(R.F10RecorderError):
        R.score_recorded(rec, "recorder")
    for history in (np.zeros((0, 8, 8), dtype=bool), np.zeros((4, 8, 8)), np.zeros((8, 8), dtype=bool), None):
        with pytest.raises(R.F10RecorderError):
            R.record_history(history)


def test_a_surviving_prefix_is_kept_and_marked_incomplete():
    history = bernoulli_history(phase0_stream(205), 10, 8, 8, 0.5)
    rec = R.Recorder(8, 8, 10, retain=(2, 9))
    for t in range(6):
        rec.observe(history[t])
    assert not rec.complete and rec.observed == 6 and rec.retained_ticks() == 4 and len(rec.counts()) == 6
    assert np.array_equal(rec.retained_states(), history[2:6]) and len(rec.packed()) == 4 * 64 // 8
    early = R.Recorder(8, 8, 10, retain=(2, 9))
    early.observe(history[0])
    assert early.retained_ticks() == 0 and early.packed() == b""


class _Subclass(np.ndarray):
    """Any subclass of numpy.ndarray: refused, because a subclass can change what arithmetic means."""


def _masked(x, all_false=False):
    mask = np.zeros(x.shape, dtype=bool)
    if not all_false:
        mask[..., 0, 0] = True                                        # cell (0, 0) missing, at every tick of a history
    return np.ma.array(x, mask=mask)


def test_masked_and_subclassed_arrays_are_refused_before_any_arithmetic():
    """L2 round 1, D1. Deterministic arrays; no stream and no lattice."""
    ones, zeros = np.ones((17, 8, 8), dtype=bool), np.zeros((17, 8, 8), dtype=bool)
    assert M.score_pair(ones, zeros).scores["D1"] == 0.5 and M.score_pair(ones, zeros).scores["D2"] == 2016.0
    refused = [_masked(ones), _masked(ones, all_false=True), _masked(ones.astype(np.int64)), _masked(ones.astype(np.uint8), all_false=True),
               ones.view(_Subclass), ones.astype(np.int8).view(_Subclass)]
    for bad in refused:
        for pair in ((bad, zeros), (zeros, bad), (bad, bad)):         # both replica positions
            for scorer in (M.score_pair, M.direct_sum_score, M.direct_sums, M.signed_difference):
                with pytest.raises(M.F10InvalidInput) as info:
                    scorer(*pair)
                assert type(info.value) is M.F10InvalidInput          # the declared refusal, not numpy's MaskError and not the shape subtype
    with pytest.raises(M.F10InvalidInput, match="masked array"):
        M.score_pair(_masked(ones), zeros)
    for bad in (_masked(ones), _masked(ones, all_false=True), ones.view(_Subclass)):
        with pytest.raises(R.F10RecorderError):
            R.record_history(bad)
        with pytest.raises(R.F10RecorderError):
            R.pack_states(bad)
    rec = R.Recorder(8, 8, 3, retain=(0, 2))
    rec.observe(ones[0])
    before = (rec.observed, rec.counts().tolist(), rec.packed(), rec.retained_ticks(), rec.complete)
    for bad in (_masked(ones[1]), _masked(ones[1], all_false=True), ones[1].view(_Subclass), _masked(ones[1].astype(np.int64))):
        with pytest.raises(R.F10RecorderError):
            rec.observe(bad)
        assert (rec.observed, rec.counts().tolist(), rec.packed(), rec.retained_ticks(), rec.complete) == before     # a refused state changes nothing
    rec.observe(zeros[1]); rec.observe(ones[2])
    assert rec.complete and rec.counts().tolist() == [64, 0, 64] and np.array_equal(rec.retained_states(), np.array([ones[0], zeros[1], ones[2]]))
    empty = M.score_pair(zeros[:0], zeros[:0])                        # ordinary arrays and zero-length scoring are as before
    assert set(empty.unavailable) == set(SCORES) and M.score_pair(ones.astype(np.uint8), zeros.astype(np.int64)).scores["D1"] == 0.5


def test_f6_passes_only_on_its_prescribed_shape_refusal(monkeypatch):
    """L2 round 1, D2. An invalid-input error that is not the declared shape mismatch is an apparatus failure and must propagate (contract section 10.4)."""
    assert issubclass(M.F10ShapeMismatch, M.F10InvalidInput) and R.run_fixture("F6").passed
    with pytest.raises(M.F10ShapeMismatch) as info:
        M.score_pair(np.zeros((64, 7, 8), dtype=bool), np.zeros((64, 8, 8), dtype=bool))
    assert (info.value.shape_a, info.value.shape_b) == ((64, 7, 8), (64, 8, 8))
    real_unpack = R.unpack_states

    def nonfinite_readback(*args, **kwargs):                          # L2's counterexample: one NaN in the 7x8 readback only
        out = real_unpack(*args, **kwargs)
        if out.shape[1:] == (7, 8):
            out = out.astype(np.float64)
            out.flat[0] = np.nan
        return out

    monkeypatch.setattr(R, "unpack_states", nonfinite_readback)
    with pytest.raises(M.F10InvalidInput, match="nonfinite") as info:
        R.run_fixture("F6")
    assert type(info.value) is M.F10InvalidInput
    assert [R.run_fixture(n).passed for n in ("F1", "F2", "F3", "F4", "F5")] == [True] * 5     # the fault is confined to F6
    with pytest.raises(M.F10InvalidInput, match="nonfinite"):
        R.run_fixtures()
    monkeypatch.undo()

    def unexpected(xa, xb):
        raise M.F10InvalidInput("an unexpected invalid value")

    monkeypatch.setattr(M, "score_pair", unexpected)
    with pytest.raises(M.F10InvalidInput, match="unexpected invalid value"):
        R.run_fixture("F6")
    monkeypatch.undo()
    real = M.fixture_histories
    monkeypatch.setattr(M, "fixture_histories", lambda name: tuple(_masked(x, all_false=True) for x in real(name)))
    with pytest.raises(R.F10RecorderError):                           # a fault before scoring is not F6's refusal either
        R.run_fixture("F6")
    monkeypatch.undo()
    monkeypatch.setattr(M, "fixture_histories", lambda name: (np.zeros((64, 6, 8), dtype=bool), np.zeros((64, 8, 8), dtype=bool)))
    other = R.run_fixture("F6")                                       # a shape mismatch, but not the declared 7x8 against 8x8
    assert other.passed is False and other.outcome == "not as prescribed"
    monkeypatch.undo()
    result = R.run_fixture("F6")
    assert result.passed and result.outcome == "refused as prescribed" and "(64, 7, 8) and (64, 8, 8)" in result.detail


def test_a_pair_of_recorders_watches_and_retains_the_same_ticks():
    history = bernoulli_history(phase0_stream(209), 16, 8, 8, 0.5)

    def recorded(n_states, retain):
        rec = R.Recorder(8, 8, n_states, retain=retain)
        for t in range(n_states):
            rec.observe(history[t])
        return rec

    a = recorded(10, (2, 9))
    assert R.score_recorded(a, recorded(10, (2, 9))).ticks == 8
    for other in (recorded(10, (1, 8)), recorded(11, (2, 9)), recorded(12, (4, 11))):     # eight retained ticks each, at other times
        assert other.retained_ticks() == 8
        with pytest.raises(R.F10RecorderError, match="retain the same ticks"):
            R.score_recorded(a, other)
        with pytest.raises(R.F10RecorderError, match="retain the same ticks"):
            R.score_recorded(other, a)


def _markov_run(key_rest, ticks, record):
    """A state-dependent synthetic history, one full-grid uniform per tick whatever the states are. Not a lattice: no neighbour is read."""
    stream = phase0_stream(*key_rest)
    state = stream.random((8, 8)) < 0.25
    rec = R.Recorder(8, 8, ticks + 1, retain=(0, ticks)) if record else None
    states = [state.copy()]
    if rec is not None:
        rec.observe(state)
    for _ in range(ticks):
        u = stream.random((8, 8))
        state = np.where(state, u >= 0.2, u < 0.1)
        states.append(state.copy())
        if rec is not None:
            rec.observe(state)
    return states, stream.state(), stream.draws, rec


def test_recording_does_not_interfere_with_the_stream_or_the_states():
    on_states, on_final, on_draws, rec = _markov_run((206,), 64, True)
    off_states, off_final, off_draws, none = _markov_run((206,), 64, False)
    assert none is None and len(on_states) == 65
    assert all(np.array_equal(a, b) for a, b in zip(on_states, off_states))     # identical states at every tick
    assert on_final == off_final and on_draws == off_draws == 65 * 64           # identical final generator states
    assert np.array_equal(rec.retained_states(), np.array(on_states)) and np.array_equal(rec.counts(), [int(s.sum()) for s in on_states])
    other_states, other_final, _, _ = _markov_run((207,), 64, False)
    assert other_final != on_final and not all(np.array_equal(a, b) for a, b in zip(on_states, other_states))


def test_scoring_through_the_recorder_is_scoring_the_stored_record():
    stream = phase0_stream(208)
    xa, xb = bernoulli_history(stream, 64, 8, 8, 0.4), bernoulli_history(stream, 64, 8, 8, 0.4)
    ra, rb = R.record_history(xa), R.record_history(xb)
    through, plain, direct = R.score_recorded(ra, rb), M.score_pair(xa, xb), M.direct_sum_score(xa, xb)
    assert dict(through.accumulators) == dict(plain.accumulators) == dict(direct.accumulators) and dict(through.scores) == dict(plain.scores)
    flipped = bytearray(ra.packed()); flipped[0] ^= 0x80
    changed = M.score_pair(R.unpack_states(bytes(flipped), 64, 8, 8), rb.retained_states())
    assert dict(changed.accumulators) != dict(plain.accumulators)     # one stored bit changes the score: the stored form is what is scored


# ---------------------------------------------------------------------------------------------------
# E. What M1 does not contain
# ---------------------------------------------------------------------------------------------------
def _tree(name):
    with open(os.path.join(F10_DIR, name), "rb") as fh:
        return ast.parse(fh.read().decode("utf-8"))


def test_m1_imports_only_the_standard_library_numpy_and_itself():
    allowed = {"__future__", "copy", "dataclasses", "hashlib", "itertools", "json", "math", "types", "typing", "numpy"}
    for name in M1_FILES:
        for node in ast.walk(_tree(name)):
            if isinstance(node, ast.Import):
                assert all(alias.name in allowed for alias in node.names), (name, [a.name for a in node.names])
            elif isinstance(node, ast.ImportFrom):
                if node.level == 0:
                    assert node.module in allowed, (name, node.module)
                else:                                                 # a relative import reaches a sibling of M1 only
                    assert node.level == 1 and node.module is None and all(a.name in ("config", "measures") for a in node.names), (name, ast.dump(node))


def test_only_streams_builds_a_generator_and_only_random_is_drawn():
    builders = {"SeedSequence", "PCG64", "Generator", "default_rng", "RandomState", "BitGenerator", "random_raw", "seed"}
    samplers = {"integers", "choice", "normal", "standard_normal", "uniform", "binomial", "permutation", "shuffle", "bytes", "poisson", "exponential"}
    for name in M1_FILES:
        attributes = {node.attr for node in ast.walk(_tree(name)) if isinstance(node, ast.Attribute)}
        names = {node.id for node in ast.walk(_tree(name)) if isinstance(node, ast.Name)}
        assert not attributes & samplers, (name, attributes & samplers)
        assert "step" not in attributes | names, name                 # no lattice step is named in M1
        if name != "streams.py":
            assert not (attributes | names) & builders, (name, (attributes | names) & builders)
            assert "random" not in attributes, name
    stream_attributes = [node.attr for node in ast.walk(_tree("streams.py")) if isinstance(node, ast.Attribute)]
    assert stream_attributes.count("SeedSequence") == 1 and stream_attributes.count("PCG64") == 1


def test_importing_m1_loads_no_earlier_flight():
    code = ("import sys; from mfa_instrument.f10 import config, streams, measures, recorder; "
            "bad = sorted(m for m in sys.modules if m.startswith('mfa_instrument.') and not m.startswith('mfa_instrument.f10')); "
            "print(bad); sys.exit(1 if bad else 0)")
    done = subprocess.run([sys.executable, "-c", code], cwd=INSTRUMENT, capture_output=True, text=True)
    assert done.returncode == 0, done.stdout + done.stderr
