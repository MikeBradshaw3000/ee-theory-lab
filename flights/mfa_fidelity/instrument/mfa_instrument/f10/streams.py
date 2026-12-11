"""mfa_instrument.f10.streams — the stream keys of Contract F10 v0.2 §6 and the one way a stream is built.

Every stream is numpy.random.Generator(PCG64(SeedSequence(key))) with

    key = (10, 20261208, phase, case_id, target_id, gain_id, floor_id, replication_id, copy_id).

Phases 1 to 4 are qualification, calibration, evaluation and the recorder checks; their keys are the
1,058 tuples of §6.1. Phase 0 is reserved for tests and is never of record (§6.4).

§6.4: keys of phases 1 to 4 are instantiated only in the run of record. A generator for such a key is
therefore refused unless the caller states `run_of_record=True`. Only the runner of module M4 does.
Enumerating the declared key tuples builds no SeedSequence and no generator.

§6.3: every draw is a float64 uniform from `Generator.random`. `F10Stream` exposes that one sampler,
counts the uniforms drawn, and gives a copy of the generator state for comparisons. These keys are
outside the Flight 9 key system; nothing of `f9.streams` is used.
"""
from __future__ import annotations

import copy
import itertools
from typing import Dict, Iterator, Tuple

import numpy as np

from . import config as C

KEY_LENGTH = len(C.F10_KEY_LABEL) + len(C.F10_KEY_ELEMENTS)          # 9
TEST_ELEMENT_LIMIT = 2 ** 32                                          # a phase 0 element is an integer in [0, 2**32)
_PHASE_RANGES: Dict[int, Tuple[Tuple[int, int], ...]] = {ph: ranges for ph, _, ranges in C.F10_PHASES}


class F10StreamError(ValueError):
    """A key is not a declared key, or a stream of record was asked for outside the run of record."""


def _is_int(x) -> bool:
    return isinstance(x, (int, np.integer)) and not isinstance(x, (bool, np.bool_))


def check_key(key) -> Tuple[int, ...]:
    """Return the key as a tuple of nine Python integers, or refuse it. Phases 1 to 4 accept only the declared tuples."""
    if not isinstance(key, (tuple, list)) or len(key) != KEY_LENGTH or not all(_is_int(x) for x in key):
        raise F10StreamError("a key is nine integers: (10, 20261208, phase, case_id, target_id, gain_id, floor_id, replication_id, copy_id)")
    key = tuple(int(x) for x in key)
    if key[:2] != C.F10_KEY_LABEL:
        raise F10StreamError("a key begins (10, 20261208)")
    phase, rest = key[2], key[3:]
    if phase == C.F10_TEST_PHASE:
        if not all(0 <= x < TEST_ELEMENT_LIMIT for x in rest):
            raise F10StreamError("a phase 0 element is an integer in [0, 2**32)")
        return key
    if phase not in _PHASE_RANGES:
        raise F10StreamError("the phase is not 0 to 4")
    for name, x, (lo, hi) in zip(C.F10_KEY_ELEMENTS[1:], rest, _PHASE_RANGES[phase]):
        if not lo <= x <= hi:
            raise F10StreamError("%s = %d is outside the declared range %d to %d of phase %d" % (name, x, lo, hi, phase))
    return key


def make_key(phase, case_id=0, target_id=0, gain_id=0, floor_id=0, replication_id=0, copy_id=0) -> Tuple[int, ...]:
    """The key of §6.1 from its seven elements after the label. Every unused element is zero."""
    return check_key(C.F10_KEY_LABEL + (phase, case_id, target_id, gain_id, floor_id, replication_id, copy_id))


def is_of_record(key) -> bool:
    """True for a key of phases 1 to 4. A phase 0 key is never of record."""
    return check_key(key)[2] != C.F10_TEST_PHASE


def declared_count(phase: int) -> int:
    if phase not in _PHASE_RANGES:
        raise F10StreamError("declared keys exist for phases 1 to 4 only")
    n = 1
    for lo, hi in _PHASE_RANGES[phase]:
        n *= hi - lo + 1
    return n


def declared_keys(phase: int) -> Iterator[Tuple[int, ...]]:
    """The declared key tuples of one phase, in ascending order of (case, target, gain, floor, replication, copy).

    Tuples only: no SeedSequence and no generator is built here.
    """
    if phase not in _PHASE_RANGES:
        raise F10StreamError("declared keys exist for phases 1 to 4 only")
    for rest in itertools.product(*[range(lo, hi + 1) for lo, hi in _PHASE_RANGES[phase]]):
        yield C.F10_KEY_LABEL + (phase,) + tuple(rest)


def generator_from_key(key, *, run_of_record: bool = False) -> np.random.Generator:
    """numpy.random.Generator(PCG64(SeedSequence(key))) (§6.1). Phases 1 to 4 only with run_of_record=True (§6.4)."""
    key = check_key(key)
    if key[2] != C.F10_TEST_PHASE and run_of_record is not True:
        raise F10StreamError("a key of phases 1 to 4 is instantiated only in the run of record (contract §6.4)")
    return np.random.Generator(np.random.PCG64(np.random.SeedSequence(list(key))))


class F10Stream:
    """One stream: its key, its generator, and the count of float64 uniforms drawn from it (§6.2, §6.3)."""

    __slots__ = ("_key", "_gen", "_draws")

    def __init__(self, key, *, run_of_record: bool = False):
        self._key = check_key(key)
        self._gen = generator_from_key(self._key, run_of_record=run_of_record)
        self._draws = 0

    @property
    def key(self) -> Tuple[int, ...]:
        return self._key

    @property
    def draws(self) -> int:
        """Float64 uniforms drawn so far."""
        return self._draws

    def random(self, shape) -> np.ndarray:
        """Float64 uniforms in [0, 1) from Generator.random, the only sampler (§6.3). shape is a positive int or a tuple of them."""
        dims = (shape,) if _is_int(shape) else shape
        if not isinstance(dims, tuple) or len(dims) == 0 or not all(_is_int(d) and d >= 1 for d in dims):
            raise F10StreamError("a draw shape is a positive integer or a non-empty tuple of positive integers")
        u = self._gen.random(tuple(int(d) for d in dims))
        self._draws += int(u.size)
        return u

    def state(self) -> dict:
        """A copy of the bit generator's state, for comparing two replays of one key (§4.6)."""
        return copy.deepcopy(self._gen.bit_generator.state)
