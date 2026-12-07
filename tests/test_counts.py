"""Gate: recomputed alkane isomer counts must equal OEIS A000602 (n<=12)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from enumerate import census, OEIS_A000602

def test_counts_match_oeis():
    c = census(12)
    for n in range(1, 13):
        assert c[n] == OEIS_A000602[n], (n, c[n], OEIS_A000602[n])

if __name__ == "__main__":
    test_counts_match_oeis()
    print("test_counts_match_oeis: EXIT 0")
