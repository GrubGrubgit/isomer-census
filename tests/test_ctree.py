"""Gates: centroid generator == networkx filter (n<=14); DP counter agrees
(n<=16) and hits banked A000602 spot values (20, 24)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ctree import count_bounded, count_free
from enumerate import census

def test_matches_networkx():
    ref = census(14)
    for n in range(1, 15):
        assert count_bounded(n) == ref[n], (n, count_bounded(n), ref[n])

def test_dp_counter():
    for n in range(1, 17):
        assert count_free(n) == count_bounded(n), n
    assert count_free(20) == 366319
    assert count_free(24) == 14490245

if __name__ == "__main__":
    test_matches_networkx()
    test_dp_counter()
    print("test_ctree: EXIT 0")
