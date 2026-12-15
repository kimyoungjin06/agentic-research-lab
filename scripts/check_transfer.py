"""Check the teaching copies against the lab's reference inputs. Standard library only."""
import argparse
import hashlib
import json
import math
from pathlib import Path

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--lab", type=Path, help="Workshop lab directory")
parser.add_argument("--model", type=Path, help="Visualization model.json")
args = parser.parse_args()
export = root / "exports/damped-oscillation"
data = root / "projects/damped-oscillation/data"
model = json.loads((export / "model.json").read_text(encoding="utf-8"))

def equal(a, b, item):
    if a != b:
        raise SystemExit(f"Mismatch: {item}")

equal((data / "01.csv").read_bytes(), (export / "data.csv").read_bytes(), "export")
equal(hashlib.sha256((data / "01.csv").read_bytes()).hexdigest(), model["data_sha256"], "digest")
half = math.log(2) / model["parameters"]["gamma"]
if not math.isclose(half, model["amplitude_half_life_s"], rel_tol=1e-8):
    raise SystemExit("Amplitude half-life differs")
if args.model:
    other = json.loads(args.model.read_text(encoding="utf-8"))
    for key in ("data_sha256", "units", "parameters", "equation", "amplitude_half_life_s"):
        equal(model[key], other[key], key)
if args.lab:
    for name in ("01.csv", "02.csv", "05.csv", "06.csv"):
        dest = args.lab / ("data" if name == "01.csv" else "tools/inputs") / name
        equal((data / name).read_bytes(), dest.read_bytes(), name)
print(f"OK  half-life={half:.6f} s  workshop={bool(args.lab)}  visualization={bool(args.model)}")
