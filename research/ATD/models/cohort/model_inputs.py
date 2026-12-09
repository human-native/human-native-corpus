from pathlib import Path
from hashlib import sha256
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "inputs" / "cohort"
DEM = DATA / "P08_UN_WPP_COHORT_REPLACEMENT"
EXP = DATA / "P09B_COHORT_NORM_EXPOSURE"
MENTOR = DATA / "P09BR1_NORM_REFERENCE_DYNAMICS"
MAIN = "N2015_D5_central_R5"
GROUPS = ["older", "Z", "Alpha", "later"]

def fingerprint(path):
    return sha256(path.read_bytes()).hexdigest()
