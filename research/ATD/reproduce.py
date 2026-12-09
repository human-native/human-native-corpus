from hashlib import sha256
import csv
import io
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
for name, expected in json.loads((root / "manifest.json").read_bytes()).items():
    if sha256((root / name).read_bytes()).hexdigest() != expected:
        raise ValueError(f"Input file fingerprint differs: {name}")
for script in ("models/cohort/course_change.py", "models/practice/run.py"):
    subprocess.run([sys.executable, "-B", "-X", "utf8", str(root / script)], cwd=root, check=True)
for name, expected in json.loads((root / "expected.json").read_bytes()).items():
    data = (root / name).read_bytes().replace(b"\r\n", b"\n")
    count = sum(1 for _ in csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))
    if count != expected["rows"] or sha256(data).hexdigest() != expected["lf_sha256"]:
        raise ValueError(f"Result differs: {name}")
    print(f"Verified {count} rows: {name}")
