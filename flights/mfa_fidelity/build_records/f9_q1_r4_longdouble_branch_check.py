"""L1's check of the two branches of the round-4 line in test_continuous_refuses_input_that_is_not_float64. numpy's
longdouble is float64 on Windows and a wider type on Linux. L1's container is Linux, so the Windows branch is reached
here by naming float64 `longdouble` for the length of one call. That is a stand-in for the platform, not a Windows run."""
import sys
import numpy as np
sys.path.insert(0, "tests")
import test_f9_q1 as T
print("python", sys.version.split()[0], "numpy", np.__version__, "platform", sys.platform)
print("native: longdouble is", np.dtype(np.longdouble), "| same as float64:", np.dtype(np.longdouble) == np.dtype(np.float64))
T.test_continuous_refuses_input_that_is_not_float64(); print("native branch: test passed")
real = np.longdouble
try:
    np.longdouble = np.float64
    print("stand-in: longdouble is", np.dtype(np.longdouble), "| same as float64:", np.dtype(np.longdouble) == np.dtype(np.float64))
    T.test_continuous_refuses_input_that_is_not_float64(); print("float64 branch: test passed")
finally:
    np.longdouble = real
# the round-3 line under the same stand-in: the failure of the first canonical run
ok = np.full((T.S, T.L, T.L), 0.3)
np.longdouble = np.float64
try: print("round-3 expectation under the stand-in: refused =", T._refused(T.K.continuous_sample_geometry, ok.astype(np.longdouble)))
finally: np.longdouble = real
