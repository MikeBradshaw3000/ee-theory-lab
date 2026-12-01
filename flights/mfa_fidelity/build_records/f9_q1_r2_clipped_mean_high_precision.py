"""L1's check of the two small-sigma examples of L2's Q1 round-1 review (section 4.1) at 60 significant digits, and of the
order-dependence Q1-13 discloses. Uses mpmath (not a dependency of the instrument). Nothing here is part of the instrument."""
import sys
import mpmath as mp
import numpy as np
mp.mp.dps = 60
print("python", sys.version.split()[0], "numpy", np.__version__, "mpmath", mp.__version__)


def clipped_mean(m, s):
    m, s = mp.mpf(m), mp.mpf(s)
    a, b = -m / s, (1 - m) / s
    Phi = lambda x: mp.erfc(-x / mp.sqrt(2)) / 2
    phi = lambda x: mp.exp(-x * x / 2) / mp.sqrt(2 * mp.pi)
    return m * (Phi(b) - Phi(a)) - s * (phi(b) - phi(a)) + (1 - Phi(b))


m = float(np.nextafter(0.2, 1.0))
v = clipped_mean(m, 0.001); print("m = nextafter(0.2, 1), sigma = 0.001:", mp.nstr(v, 30), "-> nearest float", repr(float(v)))
v = clipped_mean(0.0, 1e-20); print("m = 0, sigma = 1e-20:", mp.nstr(v, 12))


def pipeline(v):
    """Q1-13's arithmetic on forty seed values v at every cell: index-order sum from zero, / 40.0, nine-fold sum, / 9.0."""
    acc = 0.0
    for s in range(40): acc += v
    p = acc / 40.0
    t = 0.0
    for k in range(9): t += p
    return acc, p, t / 9.0


print("forty seed values of 0.2: sum, seed mean, computed 3x3 mean:", [repr(x) for x in pipeline(0.2)])
t = 0.0
for k in range(9): t += 0.2
print("a population value of 0.2: computed 3x3 mean:", repr(t / 9.0))
