"""The integer level records pinned in tests/test_f9_m3c.py, made on a chosen copy of the instrument.

Usage: python f9_m3c_pin_integer_records.py <instrument dir whose mfa_instrument is used> <path of tests/test_f9_m3c.py>

Run by L1 against the instrument as placed BEFORE the continuous entry (a fresh clone of main at 2d3f9eb) to make the
pins, and against the edited instrument to show they are unchanged. The cases and the digest function are the test
file's own; only the evaluator under them differs."""
import hashlib, importlib.util, os, sys, tempfile
inst, test_path = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
sys.path.insert(0, inst)
import numpy
from mfa_instrument.f9 import evaluator as E, identities as I
spec = importlib.util.spec_from_file_location("t_m3c", test_path); T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
sha = lambda p: hashlib.sha256(open(p, "rb").read().replace(b"\r\n", b"\n")).hexdigest()
print("python", sys.version.split()[0], "numpy", numpy.__version__)
print("evaluator.py", sha(os.path.join(inst, "mfa_instrument", "f9", "evaluator.py")), "has the continuous entry:", hasattr(E, "evaluate_level_continuous"))
print("test_f9_m3c.py", sha(test_path))
d = tempfile.mkdtemp(); I.write_bundle(d); arrays = I.load_bundle(d)[1]
fams = {t: E.index_families(arrays, t) for t in ("T0", "TA", "TB")}
rows = T.constructed_rows()
print("constructed rows", hashlib.sha256(rows.astype("<i8").tobytes()).hexdigest(), "max multiplicity", int(rows.max()))
for case in T._pinned_cases(fams):
    name = case[0]
    rec = T._pinned_record(case, rows)
    summary = {n: ((x["result"], x["cause"], x.get("n_C"), x.get("n_A"), x.get("n_I"))) for n, x in sorted(rec["indices"].items())}
    print(T._integer_digest(rec), "|", name, "| cells", rec["point"]["region_cells"], "bonds", rec["point"]["bonds"], "|", summary, "|", rec.get("invalid_reasons"))
