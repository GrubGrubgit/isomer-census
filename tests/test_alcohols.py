"""Gate: secondary vs OEIS A000599, tertiary vs A000600 (n<=15)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from alcohols import alcohol_classes

# OEIS b-files, index = carbon count.
A599 = {0:0,1:0,2:0,3:1,4:1,5:3,6:6,7:15,8:33,9:82,10:194,11:482,
        12:1188,13:2988,14:7528,15:19181}
A600 = {0:0,1:0,2:0,3:0,4:1,5:1,6:3,7:7,8:17,9:40,10:102,11:249,
        12:631,13:1594,14:4074,15:10443}

def test_alcohol_classes():
    for n in range(1, 16):
        t, p, s, tt = alcohol_classes(n)
        assert t == p + s + tt, n
        assert s == A599[n], (n, s)
        assert tt == A600[n], (n, tt)

if __name__ == "__main__":
    test_alcohol_classes()
    print("test_alcohols: EXIT 0")
