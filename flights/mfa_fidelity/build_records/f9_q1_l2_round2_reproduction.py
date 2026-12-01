import sys, numpy as np
from mfa_instrument.f9 import certification as K
print(sys.version.split()[0], np.__version__)
for bad_value in (-2.0, 1.5):
    raw = np.full((40, 100, 100), 0.1, dtype=np.float64); raw[0, 0, 0] = bad_value
    masked = np.ma.array(raw, mask=False); masked.mask[0, 0, 0] = True
    print(bad_value, isinstance(masked, np.ndarray), masked.dtype, masked.min(), masked.max())
    try: print("masked:", K.continuous_sample_geometry(masked))
    except K.F9CertificationError as e: print("masked refused:", e)
    try: print("raw:", K.continuous_sample_geometry(raw))
    except K.F9CertificationError as e: print("raw refused:", e)
x = np.zeros((40, 100, 100)); x[:8, 20:60, :] = 1.0; x[8, 20:60, :] = 8.7e-16
print("section 5.1 witness, submitted source:", K.continuous_sample_geometry(x))
# other ndarray subclasses and the same route into the other entries
m2 = np.ma.array(np.full((100, 100), 0.1), mask=False); m2[0, 0] = 5.0; m2.mask[0, 0] = True
try: print("population_region masked:", int(K.population_region(m2)[0].sum()))
except K.F9CertificationError as e: print("population_region masked refused:", e)
c = np.ma.array(np.zeros((40, 100, 100), dtype=np.int64), mask=False); c[0, 0, 0] = 5000; c.mask[0, 0, 0] = True
try: print("sample_geometry masked:", K.sample_geometry(c))
except K.F9CertificationError as e: print("sample_geometry masked refused:", e)
t = np.ma.array(np.zeros((100, 100), dtype=np.int64), mask=False); t[0, 0] = 5000; t.mask[0, 0] = True
try: print("IntegerMap masked:", int(K.population_region(K.IntegerMap(t, 1000))[0].sum()))
except K.F9CertificationError as e: print("IntegerMap masked refused:", e)
