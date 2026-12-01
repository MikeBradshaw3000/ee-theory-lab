import sys
import numpy as np
from mfa_instrument.f9 import certification as K
print(sys.version.split()[0], np.__version__)
# D1 witness, review section 3.2
c, sigma = 0.13, 0.05
pv = float(K.clipped_normal_mean(np.array([c]), np.array([sigma]))[0])
print('a(c)', repr(pv), 'dist', repr(abs(pv - K.THETA)))
sample = np.full((40, 100, 100), 0.1, dtype=np.float64)
sample[:, 20:60, :] = 0.1996
sample += ((np.arange(40, dtype=np.float64) - 19.5) * 1e-6)[:, None, None]
z = (sample - c) / sigma
print('law', np.array_equal(sample, np.clip(c + sigma * z, 0.0, 1.0)),
      'min', repr(float(sample.min())), 'max', repr(float(sample.max())),
      'zmin', float(z.min()), 'zmax', float(z.max()))
try:
    K.sample_geometry(sample)
    print('ACCEPTED')
except K.F9CertificationError as exc:
    print(type(exc).__name__ + ': ' + str(exc))
print(K.sample_geometry(np.rint(1000 * sample).astype(np.int64)))
# R1 plateau, review section 4.1
p = np.full((100, 100), 0.1, dtype=np.float64); p[:50, :] = 0.2
total = np.ones((100, 100), dtype=np.int64); total[:50, :] = 2
omega = np.zeros((100, 100), dtype=np.float64); omega[1:49, :] = 1.0
fam = {'Y': K.CertifiedFamily(omega)}
for name, pop in (('float', p), ('exact', K.IntegerMap(total, 10))):
    r = K.certify_level(pop, fam)
    print(name, r)
# small-sigma examples
m = np.nextafter(0.2, 1.0)
print(repr(float(K.clipped_normal_mean(np.array([m]), np.array([0.001]))[0])))
print(repr(float(K.clipped_normal_mean(np.array([0.0]), np.array([1e-20]))[0])))
