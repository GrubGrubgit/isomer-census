# isomer-census

Exhaustive census of alkane structural isomers by graph enumeration,
machine-checked against OEIS A000602.

An alkane C(n)H(2n+2) is a carbon skeleton: a free tree on n nodes with max
degree <= 4 (each carbon of degree d takes 4-d hydrogens; on any tree these
sum to 2n+2 automatically). So counting isomers = counting degree-constrained
trees, up to isomorphism. Every count in results/ is recomputed by
tests/test_counts.py and fails loudly on any deviation from the OEIS oracle.

Status (2026-12-07): H3 -- three independent counters agree to n=18
(networkx filter, Otter centroid generator, DP counter); counts verified
against OEIS A000602 (note: NOT A000598, which counts rooted trees) out to
n=24 (14490245). DP counter sweeping 25..40 in background (resumable).
Next: heteroatom extensions (alcohols/ethers, amines); canonical SMILES
output per isomer.

Run: python3 -m pytest tests/   (or python3 tests/test_counts.py)
