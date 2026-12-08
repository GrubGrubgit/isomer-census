"""Pure-count DP census matches banked oracles (no tree generation)."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from count_dp import count_free

def load_known():
    known = {}
    base = os.path.join(os.path.dirname(__file__), "..", "results")
    for fn in ("census.json", "census_dp.json"):
        p = os.path.join(base, fn)
        if os.path.exists(p):
            known.update({int(k): v for k, v in json.load(open(p)).items()})
    return known

def test_dp_matches_banked():
    known = load_known()
    assert len([n for n in range(1, 28) if n in known]) >= 21, "oracles missing"
    for n in range(1, 28):
        if n in known:
            assert count_free(n) == known[n], n

def test_dp_spots_bfile():
    assert count_free(28) == 617105614
    assert count_free(40) == 62481801147341
    assert count_free(50) == 1117743651746953270

if __name__ == "__main__":
    test_dp_matches_banked()
    test_dp_spots_bfile()
    print("test_count_dp: EXIT 0")
