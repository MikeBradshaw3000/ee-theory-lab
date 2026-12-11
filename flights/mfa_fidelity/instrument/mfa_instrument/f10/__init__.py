"""mfa_instrument.f10 — Flight 10 instrument package (Contract F10 v0.2, FROZEN 2026-12-10 by the freeze
record placed at 93764a2).

A new package beside `e1/`, `f8/` and `f9/`. Nothing in those is modified or re-declared. Instrument
version string: `f10_dependence_v1` (contract §8.3).

Module M1 (this placement): `config` (the frozen declarations, the specification `F10DependenceSpec` v1
and its identity, the critical values, the floor expressions), `streams` (the keys of phases 0 to 4 and
the one way a stream is built), `measures` (the two-replica estimators with integer accumulators, the
explicit direct-sum scorer, the unavailable and invalid branches, the histories of fixtures F1 to F6)
and `recorder` (the recorder and the fixture harness). M1 imports nothing from `e1`, `f8` or `f9`,
advances no lattice and holds no key of record.
"""
